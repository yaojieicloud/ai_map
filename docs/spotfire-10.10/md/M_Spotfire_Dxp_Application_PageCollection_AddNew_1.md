# PageCollectionAddNew Method (String)

| PageCollectionAddNew Method (String) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Creates and adds a[Page](T_Spotfire_Dxp_Application_Page.md)to the document.

            The page will become the active page.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public Page AddNew( string suggestedTitle )
```

##### Parameters
suggestedTitleType:SystemStringA suggested title. A suffix will be added to the suggested title if 

            it is not unique, that is, another visual page with the name exists. 

            Note that only the first 1000 characters of the suggested title are

            considered when naming the new page.
##### Return Value
Type:[Page](T_Spotfire_Dxp_Application_Page.md)The object model representation of the page that was added.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | suggestedTitleis null. |
| ArgumentException | suggestedTitleonly contains whitespace characters. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[PageCollection Class](T_Spotfire_Dxp_Application_PageCollection.md)AddNew Overload[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)