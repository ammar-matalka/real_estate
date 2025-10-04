# Real Estate Odoo Project

## Introduction
This project is an Odoo application for managing real estate, allowing you to add new properties, view them in a list and Kanban view, and add property images. It also includes features such as adding property details (name, location, price, description, etc.) with the ability to display the image in the interface.

## Features
* Add new properties with complete details (name, property type, location, price, number of rooms, etc.).
* Upload property images and display them in the `Form` view.
* View properties in a list containing basic details.
* Ability to change the property status to "Sold" or "Not Sold".
* Support for soft delete functionality (Soft Delete), where the property status is changed to "Deleted".

## Setup Instructions

### 1. Install Odoo
To install Odoo on your device, you can follow the official installation guides from Odoo:

* [Installation on Windows](https://www.odoo.com/documentation/16.0/setup/install.html)
* [Installation on Linux](https://www.odoo.com/documentation/16.0/setup/install.html)

### 2. Add the Code to the Odoo Project
* Create a new folder inside the `addons` directory of your Odoo project.
* Place the XML and Python files of the project inside the new folder.

### 3. Add the Model and Views
* **Model**: Add the fields defined in `real.estate`, including the `image` field to upload the property image.
* **Views**: Add the XML code to define the Views (Form, List, Kanban) for displaying properties.

### 4. Set Up the Fields
Ensure the following fields are present in the model:
* `name`: Property name.
* `location`: Location.
* `property_type_id`: Property type.
* `price`: Price.
* `bedrooms`: Number of bedrooms.
* `bathrooms`: Number of bathrooms.
* `image`: Image field (used to upload the property image).
* `state`: Status (e.g., "New", "Sold", "Deleted").
* `salesperson_id`: Responsible salesperson.
* `buyer_id`: Buyer ID.

### 5. Set Up the Views
* **Form View**: The image field is included for upload in this view.
* **List View**: The image field is added to display in the list.
* **Kanban View**: A small image appears when viewing the property in the Kanban view.

### 6. Upload the Project
After adding the code and setting up Odoo, you can start Odoo and see the project in action.

## How to Use the System
* **Add a New Property**: Go to the `Real Estate` section from the main menu. Click on "Create" and add the required details, including uploading a property image.
* **View Properties**: Use the `List View` to view added properties or the `Kanban View` to see them in a compact format.
* **Change Property Status**: You can change the property status between "New", "Sold", or "Deleted" using buttons in the `Form View`.

## Example Data
### `name` field
* **Value**: "Villa in Amman"

### `price` field
* **Value**: 500,000 Jordanian Dinars

### `image` field
* **Value**: Property Image
