# FilterGroupItemVisible Property

| FilterGroupItemVisible Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets a value indicating whether this[FilterGroupItem](T_Spotfire_Dxp_Application_Filters_FilterGroupItem.md)is visible in its[FilterGroup](T_Spotfire_Dxp_Application_Filters_FilterGroup.md).Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public bool Visible { get; set; }
```

##### Property Value
Type:Booleantrueif visible; otherwise,false.
## Remarks

---
Hiding a[FilterHandle](T_Spotfire_Dxp_Application_Filters_FilterHandle.md)by setting this property to false will not

            remove the[FilterHandle](T_Spotfire_Dxp_Application_Filters_FilterHandle.md)from its group. Note that filters that are

            hidden as a cause of them not matching the[InteractiveSearchPattern](P_Spotfire_Dxp_Application_Filters_FilterPanel_InteractiveSearchPattern.md)of the[FilterPanel](T_Spotfire_Dxp_Application_Filters_FilterPanel.md)can still returntruefor queries to this property.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[FilterGroupItem Class](T_Spotfire_Dxp_Application_Filters_FilterGroupItem.md)[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)