# AxisShowAllCategories Property

| AxisShowAllCategories Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |

Note: This API is now obsolete.
Gets or sets a value indicating whether to show all categories or not.

            This property only affects categorical axes where the categories are laid out spatially.

            If set totrue, categories that are filtered out will still be visible.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Obsolete (compiler warning) in 11.4Obsolete (compiler warning) in 11.3Obsolete (compiler warning) in 11.2Obsolete (compiler warning) in 11.1Obsolete (compiler warning) in 11.0Obsolete (compiler warning) in 10.10Obsolete (compiler warning) in 7.11
## See Also

---

##### Reference
[Axis Class](T_Spotfire_Dxp_Application_Visuals_Axis.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)