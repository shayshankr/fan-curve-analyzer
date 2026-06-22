# Fan Curve Analyzer

An interactive Streamlit web application for analyzing fan curves and system curves with real-time visualization and operating point calculation.

## Features

- **Interactive Fan Curve Configuration**
  - Adjustable maximum pressure and flow rate
  - Curvature control for realistic fan characteristic curves
  - Real-time curve updates

- **System Curve Analysis**
  - Static pressure and friction coefficient settings
  - Dynamic system curve calculation
  - Intersection point detection

- **Selection Range**
  - Define acceptable operating ranges for flow rate and pressure
  - Visual shading on graph showing acceptable zones
  - Automatic validation of operating point against ranges

- **Graph Customization**
  - Adjustable graph width and height
  - White background for clean presentation
  - Professional styling with grid and labels

- **Export Options**
  - Download graphs as high-resolution PNG (300 DPI)
  - Export as PDF for reports and presentations

- **Operating Point Analysis**
  - Automatic calculation of point of operation (intersection)
  - Operating efficiency calculation
  - Range compliance status with visual indicators

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Setup

1. Clone the repository:
```bash
git clone https://github.com/yourusername/fan-curve-analyzer.git
cd fan-curve-analyzer
```

2. Create a virtual environment (optional but recommended):
```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

3. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Local Development

Run the Streamlit application:
```bash
streamlit run app.py
```

The application will open in your default web browser at `http://localhost:8501`

### Deployment on Render

#### Option 1: Using Render Dashboard (Recommended)

1. Go to [render.com](https://render.com) and sign in
2. Click "New +" → "Web Service"
3. Connect your GitHub repository (shayshankr/fan-curve-analyzer)
4. Fill in the deployment details:
   - **Name:** fan-curve-analyzer
   - **Environment:** Python 3
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `streamlit run app.py --server.port=10000 --server.address=0.0.0.0`
5. Click "Deploy"

#### Option 2: Using render.yaml (Automatic)

Render will automatically detect and use the `render.yaml` configuration file for deployment.

The app will be available at: `https://fan-curve-analyzer.onrender.com`

#### Option 3: Deploy to Streamlit Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Click "New app"
3. Connect your GitHub repository
4. Select `app.py` as the main file
5. Deploy

**Note:** The free tier on Render will put the app to sleep after 15 minutes of inactivity.

### How to Use

1. **Configure Fan Curve Parameters**
   - Set Maximum Pressure (Pa) - the pressure at zero flow
   - Set Maximum Flow Rate (CFM) - the flow at zero pressure
   - Adjust Curvature (0-1) for the fan characteristic shape

2. **Configure System Curve Parameters**
   - Set Static Pressure (Pa) - baseline system resistance
   - Set Friction Coefficient - flow-dependent resistance

3. **Define Selection Range**
   - Min/Max Flow Rate - acceptable flow range
   - Min/Max Pressure - acceptable pressure range

4. **Adjust Graph Size**
   - Width slider (6-16 inches)
   - Height slider (4-12 inches)

5. **View Results**
   - Operating point is automatically calculated
   - Visual confirmation if point is within selection range
   - Download graph as PNG or PDF

## Technical Details

### Fan Curve Equation
```
P = P_max × (1 - (Q/Q_max)^n)
```
Where:
- P = Static Pressure
- Q = Volume Flow Rate
- P_max = Maximum pressure (at Q=0)
- Q_max = Maximum flow rate (at P=0)
- n = Curvature exponent (1 to 3)

### System Curve Equation
```
P = P_static + friction × Q²
```
Where:
- P = System resistance pressure
- P_static = Static pressure drop
- friction = Flow-dependent resistance coefficient
- Q = Volume Flow Rate

### Point of Operation
The point of operation is found by solving:
```
Fan Curve Pressure = System Curve Pressure
```

## Dependencies

- **streamlit**: Web application framework
- **numpy**: Numerical computations
- **matplotlib**: Graph plotting and visualization
- **scipy**: Scientific computing (intersection finding)

## File Structure

```
fan-curve-analyzer/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── README.md             # This file
└── .gitignore            # Git ignore rules
```

## Example Use Cases

- **HVAC System Design**: Validate fan selection against system requirements
- **Pump Selection**: Analyze pump curves vs. system curves
- **Engineering Education**: Teach fluid mechanics and system curves
- **Equipment Commissioning**: Verify operating point meets specifications

## License

MIT License - feel free to use this project for educational and professional purposes.

## Author

Shayshank Rathore (shayshankr@gmail.com)

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Support

For issues, questions, or suggestions, please open an issue on GitHub.
