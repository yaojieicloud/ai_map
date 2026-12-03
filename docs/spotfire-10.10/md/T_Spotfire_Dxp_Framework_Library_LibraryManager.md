# LibraryManager Class

| LibraryManager Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Provides access to the TIBCO Spotfire library.

            An instance of this class is available as a service on the user level.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.LibraryLibraryManagerNamespace:[Spotfire.Dxp.Framework.Library](N_Spotfire_Dxp_Framework_Library.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public sealed class LibraryManager
```

The LibraryManager type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Links](P_Spotfire_Dxp_Framework_Library_LibraryManager_Links.md) | Gets a collection of methods for retrieving library items uri of different types. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Copy](M_Spotfire_Dxp_Framework_Library_LibraryManager_Copy.md) | Copy one or more library items to the specified folder. If an item to copy is a folder, all contained items and folders are included. The items and any descendants will all be given new IDs. All ancestors will also be updated with a new "Updated By Principal" and "Updated Timestamp". If an error occurs all changes will be rolled back. |
|   | [CreateFolder](M_Spotfire_Dxp_Framework_Library_LibraryManager_CreateFolder.md) | Creates a folder with the specified folderName in the library. The folder is created under the specified parentFolder. |
|   | [Delete](M_Spotfire_Dxp_Framework_Library_LibraryManager_Delete.md) | Deletes the specified item in the library. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [Move](M_Spotfire_Dxp_Framework_Library_LibraryManager_Move.md) | Move one or more library items to the specified folder. If an item to move is a folder all contained items and folders are included. All ancestors will also be updated with a new "Updated By Principal" and "Updated Timestamp". If an error occurs all changes will be rolled back. |
|   | [Search](M_Spotfire_Dxp_Framework_Library_LibraryManager_Search.md) | Gets a collection of items matching the specified search expression. |
|   | [SetLibraryItemMetadata](M_Spotfire_Dxp_Framework_Library_LibraryManager_SetLibraryItemMetadata.md) | Sets the metadata of an existing library item. Only the properties explicitly set in metadata object will be updated. To keep old values of Description, Keywords or Properties, do not set those properties. |
|   | [SetLibraryItemTitle](M_Spotfire_Dxp_Framework_Library_LibraryManager_SetLibraryItemTitle.md) | Sets the title of an existing library item. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryGetItem(Guid, LibraryItem, LibraryItemRetrievalOption)](M_Spotfire_Dxp_Framework_Library_LibraryManager_TryGetItem.md) | Tries to get the item associated with the specified id. Returns true if the item is found and false otherwise. On success, the item parameter is assigned and populated according to the specified metadata options. |
|   | [TryGetItem(String, LibraryItemType, LibraryItem, LibraryItemRetrievalOption)](M_Spotfire_Dxp_Framework_Library_LibraryManager_TryGetItem_1.md) | Tries to get the item associated with the specified path. Returns true if the item is found and false otherwise. On success, the item parameter is assigned and populated according to the specified metadata options. |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Library Namespace](N_Spotfire_Dxp_Framework_Library.md)