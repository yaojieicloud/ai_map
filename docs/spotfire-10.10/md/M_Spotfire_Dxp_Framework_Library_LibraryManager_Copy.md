# LibraryManagerCopy Method

| LibraryManagerCopy Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Copy one or more library items to the specified folder.

            If an item to copy is a folder, all contained items and folders are included.

            The items and any descendants will all be given new IDs.

            All ancestors will also be updated with a new "Updated By Principal" and "Updated Timestamp".

            If an error occurs all changes will be rolled back.Namespace:[Spotfire.Dxp.Framework.Library](N_Spotfire_Dxp_Framework_Library.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public LibraryItemCollection Copy( IEnumerable<LibraryItem> itemsToCopy, LibraryItem folderToCopyItemsTo, LibraryManagerConflictResolution conflictResolution )
```

##### Parameters
itemsToCopyType:System.Collections.GenericIEnumerable[LibraryItem](T_Spotfire_Dxp_Framework_Library_LibraryItem.md)The items to copy.

            Use[TryGetItem(String, LibraryItemType, LibraryItem, LibraryItemRetrievalOption)](M_Spotfire_Dxp_Framework_Library_LibraryManager_TryGetItem_1.md),[TryGetItem(Guid, LibraryItem, LibraryItemRetrievalOption)](M_Spotfire_Dxp_Framework_Library_LibraryManager_TryGetItem.md)or[Search(String, LibraryItemRetrievalOption)](M_Spotfire_Dxp_Framework_Library_LibraryManager_Search.md)to retrieve the items.folderToCopyItemsToType:[Spotfire.Dxp.Framework.LibraryLibraryItem](T_Spotfire_Dxp_Framework_Library_LibraryItem.md)The folder to copy the items to.conflictResolutionType:[Spotfire.Dxp.Framework.LibraryLibraryManagerConflictResolution](T_Spotfire_Dxp_Framework_Library_LibraryManager_ConflictResolution.md)The conflict resolution to use when items with the same name exists in the destination folder.
##### Return Value
Type:[LibraryItemCollection](T_Spotfire_Dxp_Framework_Library_LibraryItemCollection.md)The items copied to the new folder.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1
## See Also

---

##### Reference
[LibraryManager Class](T_Spotfire_Dxp_Framework_Library_LibraryManager.md)[Spotfire.Dxp.Framework.Library Namespace](N_Spotfire_Dxp_Framework_Library.md)