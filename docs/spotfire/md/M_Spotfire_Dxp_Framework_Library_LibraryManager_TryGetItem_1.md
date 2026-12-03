# LibraryManagerTryGetItem Method (String, LibraryItemType, LibraryItem, LibraryItemRetrievalOption)

| LibraryManagerTryGetItem Method (String, LibraryItemType, LibraryItem, LibraryItemRetrievalOption) | Spotfire 15.1 API Reference |
| --- | --- |
Tries to get the item associated with the specified path. Returnstrueif the item is found andfalseotherwise. 

            On success, theitemparameter is assigned and populated according to the 

            specified metadata options.Namespace:[Spotfire.Dxp.Framework.Library](N_Spotfire_Dxp_Framework_Library.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool TryGetItem( string path, LibraryItemType itemType, out LibraryItem item, params LibraryItemRetrievalOption[] retrievalOptions )
```

##### Parameters
pathType:SystemStringThe path of the item to get.itemTypeType:[Spotfire.Dxp.Framework.LibraryLibraryItemType](T_Spotfire_Dxp_Framework_Library_LibraryItemType.md)The type of the item. There can be several items with the same path but 

            with different types.itemType:[Spotfire.Dxp.Framework.LibraryLibraryItem](T_Spotfire_Dxp_Framework_Library_LibraryItem.md)Will be assigned with the library item ornullif no item with 

            the specified path and type can be found.retrievalOptionsType:[Spotfire.Dxp.Framework.LibraryLibraryItemRetrievalOption](T_Spotfire_Dxp_Framework_Library_LibraryItemRetrievalOption.md)Specifies the kinds of metadata that the returned 

            item shall be populated with.
##### Return Value
Type:Booleantrueif an item was found,falseotherwise.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| [LibraryException](T_Spotfire_Dxp_Framework_Library_LibraryException.md) | If an error occurs in the communication with the library. |
| ArgumentNullException | IfpathoritemTypeisnull. |
| ArgumentException | Ifpathis an empty string. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[LibraryManager Class](T_Spotfire_Dxp_Framework_Library_LibraryManager.md)TryGetItem Overload[Spotfire.Dxp.Framework.Library Namespace](N_Spotfire_Dxp_Framework_Library.md)