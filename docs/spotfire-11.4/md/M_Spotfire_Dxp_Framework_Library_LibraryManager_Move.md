# LibraryManagerMove Method

| LibraryManagerMove Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Move one or more library items to the specified folder.

            If an item to move is a folder all contained items and folders are included.

            All ancestors will also be updated with a new "Updated By Principal" and "Updated Timestamp".

            If an error occurs all changes will be rolled back.Namespace:[Spotfire.Dxp.Framework.Library](N_Spotfire_Dxp_Framework_Library.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public LibraryItemCollection Move( IEnumerable<LibraryItem> itemsToMove, LibraryItem folderToMoveItemsTo, LibraryManagerConflictResolution conflictResolution )
```

##### Parameters
itemsToMoveType:System.Collections.GenericIEnumerable[LibraryItem](T_Spotfire_Dxp_Framework_Library_LibraryItem.md)The items to move.

            Use[TryGetItem(String, LibraryItemType, LibraryItem, LibraryItemRetrievalOption)](M_Spotfire_Dxp_Framework_Library_LibraryManager_TryGetItem_1.md),[TryGetItem(Guid, LibraryItem, LibraryItemRetrievalOption)](M_Spotfire_Dxp_Framework_Library_LibraryManager_TryGetItem.md)or[Search(String, LibraryItemRetrievalOption)](M_Spotfire_Dxp_Framework_Library_LibraryManager_Search.md)to retrieve the items.folderToMoveItemsToType:[Spotfire.Dxp.Framework.LibraryLibraryItem](T_Spotfire_Dxp_Framework_Library_LibraryItem.md)The folder to move the items to.conflictResolutionType:[Spotfire.Dxp.Framework.LibraryLibraryManagerConflictResolution](T_Spotfire_Dxp_Framework_Library_LibraryManager_ConflictResolution.md)The conflict resolution to use when items with the same name exists in the destination folder.

            Note all items included in  are removed after move,

            also the items that are not moved to the new folder.
##### Return Value
Type:[LibraryItemCollection](T_Spotfire_Dxp_Framework_Library_LibraryItemCollection.md)The items moved to the new folder.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10
## See Also

---

##### Reference
[LibraryManager Class](T_Spotfire_Dxp_Framework_Library_LibraryManager.md)[Spotfire.Dxp.Framework.Library Namespace](N_Spotfire_Dxp_Framework_Library.md)