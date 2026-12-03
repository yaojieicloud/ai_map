# PageCollectionAddDuplicate Method

| PageCollectionAddDuplicate Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Creates a duplicate of the specifiedpageand adds it to this 

            collection.

            The duplicate page will become the active page.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[PageCollection Class](T_Spotfire_Dxp_Application_PageCollection.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)