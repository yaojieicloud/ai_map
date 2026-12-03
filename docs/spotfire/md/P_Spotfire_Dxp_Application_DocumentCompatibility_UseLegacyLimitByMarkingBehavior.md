# DocumentCompatibilityUseLegacyLimitByMarkingBehavior Property

| DocumentCompatibilityUseLegacyLimitByMarkingBehavior Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets a value indicating whether visualizations should use the behavior

            of versions 10.7 and prior when limited by their own marking.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool UseLegacyLimitByMarkingBehavior { get; set; }
```

##### Property Value
Type:Booleantrueif legacy behavior should be used; otherwise,false.
## Remarks

---

Up until version 10.7, marking in visualizations limited by their own marking was mostly ignored. As of version 10.7 marking is enabled, unless this flag is set to true.

When opening dxp files that have been created in version 10.7 or prior, this property will be set to true. When creating new analyses, this property will be false.

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DocumentCompatibility Class](T_Spotfire_Dxp_Application_DocumentCompatibility.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)