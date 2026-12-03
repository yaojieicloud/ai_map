# LibraryManagerTryGetItem Method (Guid, LibraryItem, LibraryItemRetrievalOption)

| LibraryManagerTryGetItem Method (Guid, LibraryItem, LibraryItemRetrievalOption) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Tries to get the item associated with the specified id. Returnstrueif the item is found andfalseotherwise. 

            On success, theitemparameter is assigned and populated according to the 

            specified metadata options.Namespace:[Spotfire.Dxp.Framework.Library](N_Spotfire_Dxp_Framework_Library.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public bool TryGetItem( Guid id, out LibraryItem item, params LibraryItemRetrievalOption[] retrievalOptions )
```

##### Parameters
idType:SystemGuidThe id of the item to get.itemType:[Spotfire.Dxp.Framework.LibraryLibraryItem](T_Spotfire_Dxp_Framework_Library_LibraryItem.md)Will be assigned with the library item ornullif no item with 

            the specified id can be found.retrievalOptionsType:[Spotfire.Dxp.Framework.LibraryLibraryItemRetrievalOption](T_Spotfire_Dxp_Framework_Library_LibraryItemRetrievalOption.md)Specifies the kinds of metadata that the returned 

            item shall be populated with.
##### Return Value
Type:Booleantrueif an item was found,falseotherwise.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| [LibraryException](T_Spotfire_Dxp_Framework_Library_LibraryException.md) | If an error occurs in the communication with the library. |
| ArgumentNullException | Ifidisnull. |
| ArgumentException | Ifidis an empty Guid. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[LibraryManager Class](T_Spotfire_Dxp_Framework_Library_LibraryManager.md)TryGetItem Overload[Spotfire.Dxp.Framework.Library Namespace](N_Spotfire_Dxp_Framework_Library.md)