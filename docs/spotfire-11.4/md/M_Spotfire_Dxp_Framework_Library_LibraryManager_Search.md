# LibraryManagerSearch Method

| LibraryManagerSearch Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets a collection of items matching the specified search expression.Namespace:[Spotfire.Dxp.Framework.Library](N_Spotfire_Dxp_Framework_Library.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public LibraryItemCollection Search( string searchExpression, params LibraryItemRetrievalOption[] retrievalOptions )
```

##### Parameters
searchExpressionType:SystemStringAn expression describing the items that shall be returned. 

            The syntax used is the same as in the search field in the "Open from Library" dialog. 

            See the topic "Searching the Library" in the TIBCO Spotfire User´s Guide for a description 

            of the search syntax.retrievalOptionsType:[Spotfire.Dxp.Framework.LibraryLibraryItemRetrievalOption](T_Spotfire_Dxp_Framework_Library_LibraryItemRetrievalOption.md)Specifies the kinds of metadata that the returned 

            items shall be populated with.
##### Return Value
Type:[LibraryItemCollection](T_Spotfire_Dxp_Framework_Library_LibraryItemCollection.md)A collection of items matching the search.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| [LibraryException](T_Spotfire_Dxp_Framework_Library_LibraryException.md) | If an error occurs in the communication with the library. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[LibraryManager Class](T_Spotfire_Dxp_Framework_Library_LibraryManager.md)[Spotfire.Dxp.Framework.Library Namespace](N_Spotfire_Dxp_Framework_Library.md)