# FilterGroupItemVisible Property

| FilterGroupItemVisible Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets a value indicating whether this[FilterGroupItem](T_Spotfire_Dxp_Application_Filters_FilterGroupItem.md)is visible in its[FilterGroup](T_Spotfire_Dxp_Application_Filters_FilterGroup.md).Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[FilterGroupItem Class](T_Spotfire_Dxp_Application_Filters_FilterGroupItem.md)[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)