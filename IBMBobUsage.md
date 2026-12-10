
# IBM Bob Usage Documentation

## Project Name

Stage Floor Tape Mark Designer

## Project Number

Project 14

## Project Category

Theatre, Stagecraft and Live Production

## Programming Language

Python

## Framework

Tkinter

## Project Description

Stage Floor Tape Mark Designer is a desktop-based
application that helps theatre technicians and stage
managers position numbered floor tape marks on a
measured theatre stage grid.

The application provides an interactive stage canvas
for adding, selecting, updating and removing floor marks.

Each floor mark contains a unique number, custom label,
X coordinate and Y coordinate.

The application also supports saving and loading
stage layouts through JSON file storage.

## Objectives

1. Create a visual theatre stage grid.
2. Place numbered floor marks accurately.
3. Manage mark coordinates.
4. Display floor-mark information.
5. Prevent duplicate numbers and positions.
6. Save and retrieve stage layouts.
7. Provide an easy-to-use desktop interface.

## Main Modules

### 1. Stage Grid Module

Displays a measured theatre stage grid with
12 columns and 8 rows.

### 2. Floor Mark Management Module

Allows users to add, update and remove floor marks.

### 3. Coordinate Management Module

Stores and validates the X and Y coordinates
of each floor mark.

### 4. Inventory Module

Displays all registered floor marks in a
coordinate-based inventory table.

### 5. Visualization Module

Displays numbered floor marks on the interactive
stage canvas.

### 6. File Management Module

Saves and loads stage layouts using JSON files.

### 7. Validation Module

Checks user input and prevents duplicate
mark numbers and occupied positions.

## User Interface Components

- Application dashboard
- Total marks counter
- X position indicator
- Y position indicator
- Mark number input
- Mark label input
- X coordinate input
- Y coordinate input
- Add floor mark button
- Update selected button
- Remove selected button
- Clear all marks button
- Stage grid canvas
- Coordinate inventory table
- Save layout button
- Load layout button

## Data Management

The application uses Python dictionaries
to manage floor-mark information.

JSON is used for persistent storage.

Example:

{
    "id": 1,
    "number": 1,
    "label": "Actor Position",
    "x": 4,
    "y": 3
}

## Expected Output

The application displays a theatre stage grid
with numbered floor tape marks at their assigned
coordinates.

Users can interact with the grid and manage
the complete floor-mark inventory.

## Testing Scenarios

1. Launch the application.
2. Add a floor mark.
3. Add multiple floor marks.
4. Select a floor mark.
5. Update its coordinates.
6. Remove a floor mark.
7. Test duplicate mark numbers.
8. Test duplicate positions.
9. Test invalid coordinates.
10. Save the stage layout.
11. Load the saved layout.
12. Clear all floor marks.

## Expected Benefits

- Simplifies theatre floor-mark planning.
- Improves coordinate accuracy.
- Organizes stage positioning information.
- Reduces manual marking errors.
- Provides reusable stage layouts.

## Development Status

Implemented as a Python Tkinter desktop
application with JSON-based storage.

## Conclusion

Stage Floor Tape Mark Designer provides a simple
and interactive way to organize theatre floor
mark positions using a visual coordinate grid.
