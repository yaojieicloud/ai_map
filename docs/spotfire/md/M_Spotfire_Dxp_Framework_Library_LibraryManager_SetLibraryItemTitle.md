# LibraryManagerSetLibraryItemTitle Method

| LibraryManagerSetLibraryItemTitle Method | Spotfire 15.1 API Reference |
| --- | --- |
Sets the title of an existing library item.Namespace:[Spotfire.Dxp.Framework.Library](N_Spotfire_Dxp_Framework_Library.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public LibraryItem SetLibraryItemTitle( LibraryItem itemToUpdate, string title )
```

##### Parameters
itemToUpdateType:[Spotfire.Dxp.Framework.LibraryLibraryItem](T_Spotfire_Dxp_Framework_Library_LibraryItem.md)The library item to update.

            Use[TryGetItem(String, LibraryItemType, LibraryItem, LibraryItemRetrievalOption)](M_Spotfire_Dxp_Framework_Library_LibraryManager_TryGetItem_1.md),[TryGetItem(Guid, LibraryItem, LibraryItemRetrievalOption)](M_Spotfire_Dxp_Framework_Library_LibraryManager_TryGetItem.md)or[Search(String, LibraryItemRetrievalOption)](M_Spotfire_Dxp_Framework_Library_LibraryManager_Search.md)to retrieve the item.titleType:SystemStringThe new title for the library item.
##### Return Value
Type:[LibraryItem](T_Spotfire_Dxp_Framework_Library_LibraryItem.md)The updated library item.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[LibraryManager Class](T_Spotfire_Dxp_Framework_Library_LibraryManager.md)[Spotfire.Dxp.Framework.Library Namespace](N_Spotfire_Dxp_Framework_Library.md)