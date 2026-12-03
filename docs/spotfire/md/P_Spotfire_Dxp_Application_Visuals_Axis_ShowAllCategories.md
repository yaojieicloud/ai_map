# AxisShowAllCategories Property

| AxisShowAllCategories Property | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Gets or sets a value indicating whether to show all categories or not.

            This property only affects categorical axes where the categories are laid out spatially.

            If set totrue, categories that are filtered out will still be visible.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use CategoryMode instead")] public bool ShowAllCategories { get; set; }
```

##### Property Value
Type:Booleantrueif all categories are to be shown; otherwise,false.
## Remarks

---
This property has been superseeded by the[CategoryMode](P_Spotfire_Dxp_Application_Visuals_Axis_CategoryMode.md)property.
## Version Information

---

##### 
Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5Obsolete (compiler warning) in 12.4Obsolete (compiler warning) in 12.3Obsolete (compiler warning) in 12.2Obsolete (compiler warning) in 12.1
## See Also

---

##### Reference
[Axis Class](T_Spotfire_Dxp_Application_Visuals_Axis.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)