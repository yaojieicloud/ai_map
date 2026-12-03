# FilterGroupItemVisible Property

| FilterGroupItemVisible Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets a value indicating whether this[FilterGroupItem](T_Spotfire_Dxp_Application_Filters_FilterGroupItem.md)is visible in its[FilterGroup](T_Spotfire_Dxp_Application_Filters_FilterGroup.md).Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[FilterGroupItem Class](T_Spotfire_Dxp_Application_Filters_FilterGroupItem.md)[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)