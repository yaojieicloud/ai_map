# LibraryManagerTryGetItem Method (String, LibraryItemType, LibraryItem, LibraryItemRetrievalOption)

| LibraryManagerTryGetItem Method (String, LibraryItemType, LibraryItem, LibraryItemRetrievalOption) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Tries to get the item associated with the specified path. Returnstrueif the item is found andfalseotherwise. 

            On success, theitemparameter is assigned and populated according to the 

            specified metadata options.Namespace:[Spotfire.Dxp.Framework.Library](N_Spotfire_Dxp_Framework_Library.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[LibraryManager Class](T_Spotfire_Dxp_Framework_Library_LibraryManager.md)TryGetItem Overload[Spotfire.Dxp.Framework.Library Namespace](N_Spotfire_Dxp_Framework_Library.md)