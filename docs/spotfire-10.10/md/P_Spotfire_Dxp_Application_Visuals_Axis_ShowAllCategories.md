# AxisShowAllCategories Property

| AxisShowAllCategories Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |

Note: This API is now obsolete.
Gets or sets a value indicating whether to show all categories or not.

            This property only affects categorical axes where the categories are laid out spatially.

            If set totrue, categories that are filtered out will still be visible.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Obsolete (compiler warning) in 10.10Obsolete (compiler warning) in 10.9Obsolete (compiler warning) in 10.8Obsolete (compiler warning) in 10.7Obsolete (compiler warning) in 10.6Obsolete (compiler warning) in 10.5Obsolete (compiler warning) in 10.4Obsolete (compiler warning) in 10.3Obsolete (compiler warning) in 10.2Obsolete (compiler warning) in 10.1Obsolete (compiler warning) in 10.0Obsolete (compiler warning) in 7.14Obsolete (compiler warning) in 7.13Obsolete (compiler warning) in 7.12Obsolete (compiler warning) in 7.11
## See Also

---

##### Reference
[Axis Class](T_Spotfire_Dxp_Application_Visuals_Axis.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)