"""
CRUD_Python_Module.py
Author: Justin Turner
Course: CS-340
Purpose: Provides CRUD (Create, Read, Update, Delete) operations for 
         the Austin Animal Center MongoDB database.
Description: This module implements the Model component of the MVC pattern,
             handling all database interactions for the animal shelter dashboard.
"""

from pymongo import MongoClient
import pymongo.errors as pm_errors 
from bson.objectid import ObjectId
import numbers 


class AnimalShelter(object):
    """
    CRUD operations for Animal collection in MongoDB.
    
    This class provides methods to Create, Read, Update, and Delete documents
    in the Austin Animal Center animals collection. It handles authentication,
    connection management, and error handling for all database operations.
    
    Attributes:
        client (MongoClient): MongoDB client instance
        database: Reference to the AAC database
        collection: Reference to the animals collection
        connected (bool): Flag indicating successful database connection
    """

    def __init__(self, username=None, password=None):
        """
        Initialize the MongoDB connection with authentication.
        
        Establishes a connection to the MongoDB database using the provided
        credentials or defaults to hardcoded credentials if none provided.
        Tests the connection with a ping command.
        
        Args:
            username (str, optional): MongoDB username. Defaults to 'aacuser'.
            password (str, optional): MongoDB password. Defaults to 'SNHU1234'.
        
        Raises:
            ConnectionFailure: If unable to connect to MongoDB
            Exception: For any other initialization errors
        """
        
        # Set authentication credentials
        # Use provided credentials from Dash app, or fall back to defaults
        if username and password:
            USER = username
            PASS = password
        else:
            USER = 'aacuser'
            PASS = 'SNHU1234' 
        
        # MongoDB connection parameters
        HOST = 'localhost'  # Database server location
        PORT = 27017        # Default MongoDB port
        DB = 'aac'          # Database name (Austin Animal Center)
        COL = 'animals'     # Collection name
        
        # Connection status flag
        self.connected = False 

        try:
            # Initialize connection using MongoDB URI format
            # authSource='admin' specifies where user credentials are stored
            self.client = MongoClient(
                f'mongodb://{USER}:{PASS}@{HOST}:{PORT}/?authSource=admin'
            )
            
            # Get references to database and collection
            self.database = self.client[DB]
            self.collection = self.database[COL]
            
            # Test connection with ping command
            self.client.admin.command('ping') 
            self.connected = True
            
        except pm_errors.ConnectionFailure as e:
            # Handle connection-specific errors
            print(f"Connection Error: Failed to connect to MongoDB. Details: {e}")
            
        except Exception as e:
            # Catch any other unexpected errors during initialization
            print(f"General Error during initialization: {e}")


    def _get_next_id(self):
        """
        Generate the next sequential integer ID for new documents.
        
        This private method finds the highest existing _id value and increments it.
        If the collection uses ObjectId (MongoDB default), returns None to allow
        MongoDB to auto-generate IDs.
        
        Returns:
            int: Next sequential ID number if collection uses integer IDs
            None: If collection uses ObjectId or is empty with ObjectId
        """
        if not self.connected:
            return None
        
        # Find document with highest _id value
        last = self.collection.find_one(sort=[("_id", -1)])
        
        # If collection is empty, start with ID 1
        if last is None or '_id' not in last:
            return 1
        
        last_id = last["_id"]
        
        # Check if last ID is a number (allows incrementing)
        if isinstance(last_id, numbers.Number):
            return last_id + 1
        else:
            # If ID is ObjectId (like imported data), return None
            # This prevents type conflicts and lets MongoDB handle ID generation
            return None 


    def create(self, data: dict) -> bool:
        """
        Create (insert) a new document into the animals collection.
        Implements the 'C' in CRUD.
        
        Args:
            data (dict): Dictionary containing animal data to insert.
                        Must be a valid dictionary with animal attributes.
        
        Returns:
            bool: True if insert was successful and acknowledged by MongoDB
                  False if insert failed or parameters were invalid
        
        Example:
            >>> shelter.create({"name": "Buddy", "animal_type": "Dog"})
            True
        """
        # Validate connection and input parameters
        if not self.connected or not data or not isinstance(data, dict):
            return False
            
        try:
            # Assign sequential ID only if data doesn't have _id
            # and we can safely generate an integer ID
            if "_id" not in data:
                next_id = self._get_next_id()
                if next_id is not None:
                    data["_id"] = next_id

            # Insert document and return acknowledgment status
            result = self.collection.insert_one(data)
            return result.acknowledged
            
        except pm_errors.OperationFailure as e:
            # Handle operation errors (permissions, validation, etc.)
            print(f"Insert Failed (Operation): {e}")
            return False
            
        except Exception as e:
            # Catch any other unexpected errors
            print(f"Insert Failed (General): {e}")
            return False


    def read(self, query: dict) -> list:
        """
        Read (query) documents from the animals collection.
        Implements the 'R' in CRUD.
        
        Args:
            query (dict): MongoDB query filter dictionary.
                         Empty dict {} returns all documents.
                         Example: {"animal_type": "Dog"}
        
        Returns:
            list: List of matching documents as dictionaries
                  Empty list [] if no matches or error occurs
        
        Example:
            >>> shelter.read({"animal_type": "Cat"})
            [{"_id": 1, "name": "Fluffy", "animal_type": "Cat"}, ...]
        """
        # Validate connection and input parameters
        if not self.connected or not isinstance(query, dict):
            return []
            
        try:
            # Execute query and convert cursor to list
            cursor = self.collection.find(query)
            results = list(cursor)
            return results
            
        except pm_errors.OperationFailure as e:
            # Handle operation errors
            print(f"Read Failed (Operation): {e}")
            return []
            
        except Exception as e:
            # Catch any other unexpected errors
            print(f"Read Failed (General): {e}")
            return []


    def update(self, query: dict, data: dict) -> int:
        """
        Update existing documents in the animals collection.
        Implements the 'U' in CRUD.
        
        Args:
            query (dict): MongoDB query filter to match documents to update
            data (dict): Update operations to perform (must use MongoDB operators)
                        Example: {"$set": {"adopted": True}}
        
        Returns:
            int: Number of documents modified
                 0 if no documents matched or error occurred
        
        Example:
            >>> shelter.update({"name": "Buddy"}, {"$set": {"adopted": True}})
            1
        """
        # Validate connection and input parameters
        if not self.connected or not isinstance(query, dict) or not isinstance(data, dict):
            return 0
            
        try:
            # Update all matching documents
            result = self.collection.update_many(query, data)
            return result.modified_count
            
        except pm_errors.OperationFailure as e:
            # Handle operation errors
            print(f"Update Failed (Operation): {e}")
            return 0
            
        except Exception as e:
            # Catch any other unexpected errors
            print(f"Update Failed (General): {e}")
            return 0


    def delete(self, query: dict) -> int:
        """
        Delete documents from the animals collection.
        Implements the 'D' in CRUD.
        
        Args:
            query (dict): MongoDB query filter to match documents to delete
                         Example: {"adopted": True}
        
        Returns:
            int: Number of documents deleted
                 0 if no documents matched or error occurred
        
        Warning:
            This operation is permanent. Use with caution.
        
        Example:
            >>> shelter.delete({"_id": 12345})
            1
        """
        # Validate connection and input parameters
        if not self.connected or not isinstance(query, dict):
            return 0
            
        try:
            # Delete all matching documents
            result = self.collection.delete_many(query)
            return result.deleted_count
            
        except pm_errors.OperationFailure as e:
            # Handle operation errors
            print(f"Delete Failed (Operation): {e}")
            return 0
            
        except Exception as e:
            # Catch any other unexpected errors
            print(f"Delete Failed (General): {e}")
            return 0