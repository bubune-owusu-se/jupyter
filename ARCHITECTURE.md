# D6T-32L-01A Thermal Viewer - Architecture & Data Flow

## 🏗️ System Architecture

```mermaid
graph TB
    subgraph "Your Windows Computer"
        subgraph "Data Layer"
            CSV[("CSV Files<br/>32x32 Thermal Data<br/>thermal_*.csv")]
            DIR["Data Directory<br/>C:\Users\bubun\...\thermal_data\raw_data"]
        end

        subgraph "Processing Layer"
            DL["Data Loader<br/>utils/data_loader.py"]
            DL_LOAD["load_csv_as_matrix()<br/>Converts CSV → 32x32 array"]
            DL_DELTA["calculate_delta()<br/>Frame2 - Frame1"]
            DL_STATS["get_temperature_stats()<br/>Min/Max/Mean/StdDev"]

            DL --> DL_LOAD
            DL --> DL_DELTA
            DL --> DL_STATS
        end

        subgraph "Visualization Layer"
            VIZ["Visualization Engine<br/>Plotly + NumPy"]
            HEATMAP["Heatmap Generator<br/>create_three_panel_figure()"]
            COLORSCALE["Colorscale Manager<br/>Hot/RdBu_r"]

            VIZ --> HEATMAP
            VIZ --> COLORSCALE
        end

        subgraph "User Interface Layer"
            NB["Jupyter Notebook<br/>thermal_viewer.ipynb"]
            WIDGETS["Interactive Widgets<br/>ipywidgets"]

            WIDGETS_DIR["Directory Selector"]
            WIDGETS_MODE["Mode Toggle<br/>Consecutive/Arbitrary"]
            WIDGETS_NAV["Navigation<br/>Prev/Next Buttons"]
            WIDGETS_SYNC["Colorscale Sync<br/>Checkbox"]
            WIDGETS_DROP["Frame Dropdowns<br/>Arbitrary Mode"]

            WIDGETS --> WIDGETS_DIR
            WIDGETS --> WIDGETS_MODE
            WIDGETS --> WIDGETS_NAV
            WIDGETS --> WIDGETS_SYNC
            WIDGETS --> WIDGETS_DROP
        end

        subgraph "Display Layer"
            BROWSER["Web Browser<br/>Chrome/Firefox/Edge"]
            PLOT["Interactive Plots<br/>Three-Panel Layout"]
            STATS_PANEL["Statistics Table<br/>HTML Display"]

            BROWSER --> PLOT
            BROWSER --> STATS_PANEL
        end

        subgraph "Server Layer"
            JUPYTER["Jupyter Server<br/>localhost:8888"]
            KERNEL["Python Kernel<br/>Executes Code"]
        end
    end

    %% Data Flow Connections
    DIR --> CSV
    CSV --> DL_LOAD
    DL_LOAD --> VIZ
    DL_DELTA --> VIZ
    DL_STATS --> STATS_PANEL

    WIDGETS_DIR --> DIR
    WIDGETS_NAV --> DL_LOAD
    WIDGETS_DROP --> DL_LOAD
    WIDGETS_SYNC --> COLORSCALE

    HEATMAP --> PLOT

    NB --> JUPYTER
    JUPYTER --> KERNEL
    KERNEL --> DL
    KERNEL --> VIZ
    KERNEL --> WIDGETS

    PLOT --> BROWSER

    %% Styling
    classDef dataStyle fill:#e1f5ff,stroke:#01579b,stroke-width:2px
    classDef processStyle fill:#fff3e0,stroke:#e65100,stroke-width:2px
    classDef uiStyle fill:#f3e5f5,stroke:#4a148c,stroke-width:2px
    classDef displayStyle fill:#e8f5e9,stroke:#1b5e20,stroke-width:2px
    classDef serverStyle fill:#fce4ec,stroke:#880e4f,stroke-width:2px

    class CSV,DIR dataStyle
    class DL,DL_LOAD,DL_DELTA,DL_STATS,VIZ,HEATMAP,COLORSCALE processStyle
    class NB,WIDGETS,WIDGETS_DIR,WIDGETS_MODE,WIDGETS_NAV,WIDGETS_SYNC,WIDGETS_DROP uiStyle
    class BROWSER,PLOT,STATS_PANEL displayStyle
    class JUPYTER,KERNEL serverStyle
```

---

## 🔄 Data Flow Diagram

```mermaid
sequenceDiagram
    participant U as User
    participant B as Browser
    participant J as Jupyter Server
    participant W as Widgets
    participant D as Data Loader
    participant V as Visualizer
    participant F as File System

    Note over U,F: Initial Setup
    U->>B: Double-click launch.bat
    B->>J: Start Jupyter Server (localhost:8888)
    J->>B: Open thermal_viewer.ipynb
    U->>B: Click "Run All Cells"
    B->>J: Execute notebook cells
    J->>W: Initialize widgets
    W->>B: Display UI controls

    Note over U,F: Loading Data
    U->>W: Enter directory path
    U->>W: Click "Load Directory"
    W->>D: Call get_csv_files(directory)
    D->>F: Scan for thermal_*.csv files
    F-->>D: Return list of file paths
    D-->>W: Return sorted file list
    W->>B: Update status: "✓ Found X files"

    Note over U,F: Viewing Frames (Consecutive Mode)
    U->>W: Click "Next" button
    W->>D: Load frame n: load_csv_as_matrix(file_n)
    D->>F: Read CSV file n
    F-->>D: Return temperature data
    D-->>W: Return 32x32 matrix (frame_n)

    W->>D: Load frame n+1: load_csv_as_matrix(file_n+1)
    D->>F: Read CSV file n+1
    F-->>D: Return temperature data
    D-->>W: Return 32x32 matrix (frame_n+1)

    W->>D: Calculate delta: calculate_delta(frame_n, frame_n+1)
    D-->>W: Return delta matrix

    W->>D: Get statistics for all three matrices
    D-->>W: Return stats (min/max/mean/std)

    W->>V: create_three_panel_figure(frame_n, frame_n+1, delta)
    V->>V: Generate heatmaps with Plotly
    V-->>W: Return interactive figure

    W->>B: Display three-panel visualization
    W->>B: Display statistics table
    B-->>U: Show interactive heatmaps

    Note over U,F: User Interaction
    U->>B: Hover over heatmap
    B-->>U: Show temperature at cursor
    U->>B: Zoom/pan visualization
    B-->>U: Update view (all local, no server calls)
```

---

## 📊 Component Breakdown

```mermaid
graph LR
    subgraph "Input Layer"
        A[CSV Files<br/>Row,Column,Temp]
    end

    subgraph "Data Processing"
        B[Pandas<br/>Read CSV]
        C[NumPy<br/>Convert to 32x32 Matrix]
        D[Calculate Delta<br/>frame2 - frame1]
        E[Calculate Stats<br/>min/max/mean/std]
    end

    subgraph "Visualization"
        F[Plotly Subplots<br/>2 rows x 2 cols]
        G[Heatmap 1<br/>Frame n<br/>Hot colorscale]
        H[Heatmap 2<br/>Frame n+1<br/>Hot colorscale]
        I[Heatmap 3<br/>Delta<br/>RdBu_r colorscale]
    end

    subgraph "User Controls"
        J[Mode Selector<br/>Consecutive/Arbitrary]
        K[Navigation<br/>Prev/Next]
        L[Dropdowns<br/>Frame Selection]
        M[Sync Toggle<br/>Colorscale]
    end

    subgraph "Output"
        N[Browser Display<br/>Interactive HTML]
    end

    A --> B
    B --> C
    C --> D
    C --> E
    C --> F
    D --> I

    F --> G
    F --> H
    F --> I

    G --> N
    H --> N
    I --> N
    E --> N

    J --> K
    J --> L
    M --> F
    K --> B
    L --> B

    classDef inputStyle fill:#bbdefb,stroke:#1976d2
    classDef processStyle fill:#fff9c4,stroke:#f57f17
    classDef vizStyle fill:#c8e6c9,stroke:#388e3c
    classDef controlStyle fill:#f8bbd0,stroke:#c2185b
    classDef outputStyle fill:#d1c4e9,stroke:#512da8

    class A inputStyle
    class B,C,D,E processStyle
    class F,G,H,I vizStyle
    class J,K,L,M controlStyle
    class N outputStyle
```

---

## 🔀 State Management Flow

```mermaid
stateDiagram-v2
    [*] --> Initialized: Launch Jupyter
    Initialized --> DirectoryLoaded: Load Directory
    DirectoryLoaded --> ConsecutiveMode: Default Mode

    state ConsecutiveMode {
        [*] --> FrameN
        FrameN --> FrameN_Plus1: Load Next Frame
        FrameN_Plus1 --> CalculateDelta: Compute Delta
        CalculateDelta --> DisplayVisualization: Render Heatmaps
        DisplayVisualization --> [*]
    }

    state ArbitraryMode {
        [*] --> SelectFrame1
        SelectFrame1 --> SelectFrame2: Choose Frame 2
        SelectFrame2 --> CalculateDeltaArb: Compute Delta
        CalculateDeltaArb --> DisplayVisualizationArb: Render Heatmaps
        DisplayVisualizationArb --> [*]
    }

    ConsecutiveMode --> ArbitraryMode: Toggle Mode
    ArbitraryMode --> ConsecutiveMode: Toggle Mode

    state SyncState {
        [*] --> Independent
        Independent --> Synchronized: Check Sync
        Synchronized --> Independent: Uncheck Sync
    }

    ConsecutiveMode --> SyncState: Change Sync
    ArbitraryMode --> SyncState: Change Sync
```

---

## 💾 Data Structure Flow

```mermaid
graph TD
    subgraph "CSV File Format"
        A["thermal_20250605_105951_raw.csv<br/>━━━━━━━━━━━━━━━━━━━━━━<br/>Row,Column,Temperature<br/>0,0,19.2<br/>0,1,17.1<br/>...<br/>31,31,22.5<br/>━━━━━━━━━━━━━━━━━━━━━━<br/>1024 rows + 1 header"]
    end

    subgraph "Pandas DataFrame"
        B["DataFrame<br/>━━━━━━━━━━━━━<br/>Row | Col | Temp<br/>0   | 0   | 19.2<br/>0   | 1   | 17.1<br/>... | ... | ...<br/>31  | 31  | 22.5"]
    end

    subgraph "NumPy Array (32x32)"
        C["matrix[32, 32]<br/>━━━━━━━━━━━━━━━━━<br/>[19.2, 17.1, ..., 20.8]<br/>[21.0, 22.5, ..., 19.3]<br/>...<br/>[18.5, 19.7, ..., 22.5]"]
    end

    subgraph "Delta Calculation"
        D["delta = frame2 - frame1<br/>━━━━━━━━━━━━━━━━━━━━<br/>[-0.5, +1.2, ..., +0.3]<br/>[+2.1, -0.8, ..., +1.5]<br/>...<br/>[-1.2, +0.4, ..., -0.7]"]
    end

    subgraph "Statistics"
        E["stats = {<br/>  'min': 17.1,<br/>  'max': 22.5,<br/>  'mean': 19.8,<br/>  'std': 1.3<br/>}"]
    end

    subgraph "Plotly Heatmap"
        F["go.Heatmap(<br/>  z=matrix,<br/>  colorscale='Hot',<br/>  zmin=17.1,<br/>  zmax=22.5<br/>)"]
    end

    subgraph "Interactive Visualization"
        G["Browser Display<br/>━━━━━━━━━━━━━━━<br/>🔥 Heatmap with:<br/>• Hover tooltips<br/>• Zoom/pan<br/>• Color legend<br/>• Pixel values"]
    end

    A -->|"load_csv_as_matrix()"| B
    B -->|"Convert to matrix"| C
    C -->|"Frame 1 & Frame 2"| D
    C -->|"get_temperature_stats()"| E
    C -->|"create_three_panel_figure()"| F
    D -->|"Delta heatmap"| F
    E -->|"Display stats"| G
    F -->|"Render"| G

    style A fill:#e3f2fd
    style B fill:#fff9c4
    style C fill:#f3e5f5
    style D fill:#ffe0b2
    style E fill:#c8e6c9
    style F fill:#ffccbc
    style G fill:#b2dfdb
```

---

## 🎨 Visualization Pipeline

```mermaid
flowchart LR
    subgraph Input["📥 Input"]
        I1[Frame n<br/>32x32 array]
        I2[Frame n+1<br/>32x32 array]
    end

    subgraph Process["⚙️ Processing"]
        P1[Calculate Delta<br/>n+1 - n]
        P2{Sync<br/>Colorscale?}
        P3[Use Global<br/>Min/Max]
        P4[Use Independent<br/>Min/Max]
    end

    subgraph Render["🎨 Rendering"]
        R1[Create Subplot<br/>2x2 Grid]
        R2[Top-Left<br/>Heatmap 1<br/>Hot colorscale]
        R3[Top-Right<br/>Heatmap 2<br/>Hot colorscale]
        R4[Bottom<br/>Delta Heatmap<br/>RdBu_r colorscale<br/>zmid=0]
    end

    subgraph Output["🖥️ Output"]
        O1[Combined Figure<br/>800px height]
        O2[Statistics Table<br/>HTML]
        O3[Interactive Display<br/>in Browser]
    end

    I1 --> P1
    I2 --> P1
    P1 --> P2

    P2 -->|Yes| P3
    P2 -->|No| P4

    P3 --> R1
    P4 --> R1

    R1 --> R2
    R1 --> R3
    R1 --> R4

    R2 --> O1
    R3 --> O1
    R4 --> O1

    I1 --> O2
    I2 --> O2
    P1 --> O2

    O1 --> O3
    O2 --> O3

    style Input fill:#e1f5fe
    style Process fill:#fff3e0
    style Render fill:#f3e5f5
    style Output fill:#e8f5e9
```

---

## 🔧 Technology Stack

```mermaid
graph TB
    subgraph "Frontend (Browser)"
        HTML["HTML/JavaScript<br/>Jupyter Notebook Interface"]
        PLOTLY["Plotly.js<br/>Interactive Visualizations"]
        WIDGETS["ipywidgets<br/>UI Controls"]
    end

    subgraph "Backend (Python)"
        JUPYTER["Jupyter<br/>Notebook Server"]
        PANDAS["Pandas<br/>CSV Processing"]
        NUMPY["NumPy<br/>Matrix Operations"]
        PLOTLYPY["Plotly Python<br/>Figure Generation"]
    end

    subgraph "Data Storage"
        FILES["File System<br/>CSV Files"]
    end

    JUPYTER --> HTML
    PANDAS --> JUPYTER
    NUMPY --> JUPYTER
    PLOTLYPY --> PLOTLY
    WIDGETS --> HTML
    FILES --> PANDAS

    style HTML fill:#4fc3f7
    style PLOTLY fill:#81c784
    style WIDGETS fill:#ba68c8
    style JUPYTER fill:#ff8a65
    style PANDAS fill:#ffd54f
    style NUMPY fill:#4db6ac
    style PLOTLYPY fill:#aed581
    style FILES fill:#90a4ae
```

---

## 📦 Module Dependencies

```mermaid
graph TD
    subgraph "thermal_viewer.ipynb"
        CELL1[Cell 1: Imports]
        CELL2[Cell 2: Directory Selection]
        CELL3[Cell 3: Visualization Functions]
        CELL4[Cell 4: UI Controls]
        CELL5[Cell 5: Update Display]
        CELL6[Cell 6: Event Handlers]
        CELL7[Cell 7: Main Interface]
    end

    subgraph "utils/data_loader.py"
        LOAD[load_csv_as_matrix]
        GET[get_csv_files]
        CALC[calculate_delta]
        STATS[get_temperature_stats]
        TIMESTAMP[extract_timestamp_from_filename]
    end

    subgraph "External Libraries"
        PD[pandas]
        NP[numpy]
        PLT[plotly.graph_objects]
        WID[ipywidgets]
        IPY[IPython.display]
    end

    CELL1 --> LOAD
    CELL1 --> GET
    CELL1 --> CALC
    CELL1 --> STATS
    CELL1 --> TIMESTAMP

    CELL2 --> GET
    CELL3 --> PLT
    CELL4 --> WID
    CELL5 --> LOAD
    CELL5 --> CALC
    CELL5 --> STATS
    CELL5 --> TIMESTAMP
    CELL5 --> PLT
    CELL6 --> CELL5
    CELL7 --> WID
    CELL7 --> IPY

    LOAD --> PD
    LOAD --> NP
    GET --> PD
    CALC --> NP
    STATS --> NP

    style CELL1 fill:#e1bee7
    style CELL2 fill:#f8bbd0
    style CELL3 fill:#c5cae9
    style CELL4 fill:#b2dfdb
    style CELL5 fill:#ffccbc
    style CELL6 fill:#c5e1a5
    style CELL7 fill:#ffe0b2
```

---

## 🎯 Execution Flow Summary

1. **Initialization**: User launches Jupyter → Notebook loads → Widgets initialize
2. **Data Loading**: User selects directory → System scans for CSV files
3. **Frame Selection**: User navigates (buttons/dropdowns) → System loads CSV data
4. **Processing**: CSV → Pandas DataFrame → NumPy 32x32 matrix
5. **Calculation**: Delta computed, statistics calculated
6. **Visualization**: Plotly creates three heatmaps
7. **Display**: Browser renders interactive plots
8. **Interaction**: User zooms/pans/hovers → All handled in browser (no server calls)

**All operations are LOCAL - nothing leaves your computer!** 🔒
