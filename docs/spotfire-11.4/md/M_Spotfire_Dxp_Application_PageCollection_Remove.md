# PageCollectionRemove Method

| PageCollectionRemove Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Removes the specified[Page](T_Spotfire_Dxp_Application_Page.md)from this page collection.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[PageCollection Class](T_Spotfire_Dxp_Application_PageCollection.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)