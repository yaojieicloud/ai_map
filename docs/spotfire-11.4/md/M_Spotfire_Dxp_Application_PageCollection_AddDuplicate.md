# PageCollectionAddDuplicate Method

| PageCollectionAddDuplicate Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates a duplicate of the specifiedpageand adds it to this 

            collection.

            The duplicate page will become the active page.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[PageCollection Class](T_Spotfire_Dxp_Application_PageCollection.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)