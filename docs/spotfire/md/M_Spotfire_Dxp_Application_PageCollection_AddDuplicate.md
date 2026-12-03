# PageCollectionAddDuplicate Method

| PageCollectionAddDuplicate Method | Spotfire 15.1 API Reference |
| --- | --- |
Creates a duplicate of the specifiedpageand adds it to this 

            collection.

            The duplicate page will become the active page.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public Page AddDuplicate( Page page )
```

##### Parameters
pageType:[Spotfire.Dxp.ApplicationPage](T_Spotfire_Dxp_Application_Page.md)The[Page](T_Spotfire_Dxp_Application_Page.md)to duplicate. It must be attached to the document.
##### Return Value
Type:[Page](T_Spotfire_Dxp_Application_Page.md)The duplicate[Page](T_Spotfire_Dxp_Application_Page.md).
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Ifpageis null. |
| ArgumentException | Ifpageis not attached to the document. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[PageCollection Class](T_Spotfire_Dxp_Application_PageCollection.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)