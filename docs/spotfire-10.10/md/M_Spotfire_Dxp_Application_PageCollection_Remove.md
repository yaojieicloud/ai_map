# PageCollectionRemove Method

| PageCollectionRemove Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Removes the specified[Page](T_Spotfire_Dxp_Application_Page.md)from this page collection.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public bool Remove( Page item )
```

##### Parameters
itemType:[Spotfire.Dxp.ApplicationPage](T_Spotfire_Dxp_Application_Page.md)The page to remove.
##### Return Value
Type:Booleantrueif the page was successfully removed from

            this page collection, otherwisefalse. This method

            also returnsfalseif the page is not found.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[PageCollection Class](T_Spotfire_Dxp_Application_PageCollection.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)