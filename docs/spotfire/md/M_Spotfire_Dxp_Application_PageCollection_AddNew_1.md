# PageCollectionAddNew Method (String)

| PageCollectionAddNew Method (String) | Spotfire 15.1 API Reference |
| --- | --- |
Creates and adds a[Page](T_Spotfire_Dxp_Application_Page.md)to the document.

            The page will become the active page.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[PageCollection Class](T_Spotfire_Dxp_Application_PageCollection.md)AddNew Overload[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)