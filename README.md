
# Stage Floor Tape Mark Designer

## Project Overview

Stage Floor Tape Mark Designer is a Python Tkinter desktop
application used to place and manage numbered floor tape marks
on a theatre stage.

It provides a visual stage grid where users can assign
coordinates to floor marks and organize stage positions.

## Features

1. Interactive theatre stage grid.
2. Add numbered floor tape marks.
3. Assign custom labels to marks.
4. Set X and Y coordinates.
5. Select marks from the canvas or inventory.
6. Update existing mark positions.
7. Remove selected marks.
8. Clear all marks.
9. Display mark coordinate information.
10. Save layouts in JSON format.
11. Load previously saved layouts.
12. Input validation and duplicate prevention.

## Technologies Used

- Python 3
- Tkinter
- ttk
- JSON
- File Handling

## Project Structure

Project_14_Stage_Floor_Tape_Mark_Designer/
│
├── main.py
├── README.md
├── IBMBobUsage.md
└── stage_marks.json

## Requirements

- Python 3.9 or above
- Tkinter (usually included with Python)
- Visual Studio Code (recommended)

No external Python packages are required.

## Installation

1. Install Python.
2. Open Visual Studio Code.
3. Open the project folder.
4. Open the terminal.
5. Run the following command:

python main.py

## How to Use

### Adding a Floor Mark

1. Enter a mark number.
2. Enter a mark label.
3. Enter the X coordinate.
4. Enter the Y coordinate.
5. Click ADD FLOOR MARK.

The mark appears on the stage grid.

### Updating a Mark

1. Select an existing mark from the canvas or inventory.
2. Change its details.
3. Click UPDATE SELECTED.

### Removing a Mark

1. Select a mark.
2. Click REMOVE SELECTED.

### Saving a Layout

1. Click SAVE LAYOUT.
2. Choose the destination.
3. Save the JSON file.

### Loading a Layout

1. Click LOAD LAYOUT.
2. Select a previously saved JSON file.
3. The saved floor marks appear on the grid.

## Coordinate System

- X coordinates: 0 to 11
- Y coordinates: 0 to 7
- Total grid cells: 96

The grid uses numbered horizontal coordinates and
lettered vertical coordinates.

## Data Storage

Stage layouts are stored in JSON format.

Each mark contains:

- ID
- Mark number
- Label
- X coordinate
- Y coordinate

## Validation

The application checks:

- Valid integer coordinates.
- Coordinates within the stage grid.
- Positive mark numbers.
- Non-empty labels.
- Duplicate mark numbers.
- Duplicate occupied positions.

## Future Enhancements

- Export stage layouts as PDF.
- Print floor-mark layouts.
- Add custom stage dimensions.
- Support drag-and-drop mark positioning.
- Add color-coded floor marks.

## Author

Developed as a theatre stage management utility
using Python and Tkinter.
