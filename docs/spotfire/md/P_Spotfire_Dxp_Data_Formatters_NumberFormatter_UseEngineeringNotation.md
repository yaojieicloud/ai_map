# NumberFormatterUseEngineeringNotation Property

| NumberFormatterUseEngineeringNotation Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets a value indicating whether or not engineering notation

            should be used, which rounds the exponent in scientific formatting

            to a multiple of 3.

            The default value isfalse.Namespace:[Spotfire.Dxp.Data.Formatters](N_Spotfire_Dxp_Data_Formatters.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool UseEngineeringNotation { get; set; }
```

##### Property Value
Type:Boolean
## Remarks

---
This property only applies when[Category](P_Spotfire_Dxp_Data_Formatters_NumberFormatter_Category.md)is

            set to[Scientific](T_Spotfire_Dxp_Data_Formatters_NumberFormatCategory.md).
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1
## See Also

---

##### Reference
[NumberFormatter Class](T_Spotfire_Dxp_Data_Formatters_NumberFormatter.md)[Spotfire.Dxp.Data.Formatters Namespace](N_Spotfire_Dxp_Data_Formatters.md)