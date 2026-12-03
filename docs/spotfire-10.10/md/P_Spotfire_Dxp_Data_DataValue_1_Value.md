# DataValueTValue Property

| DataValueTValue Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |

Note: This API is now obsolete.
Gets or sets the contained value. Note that unboxed values are used,

            unlike the property with the same name in the base class.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use the ValidValue property.")] public T Value { get; set; }
```

##### Property Value
Type:[T](T_Spotfire_Dxp_Data_DataValue_1.md)
## Remarks

---
The value is always the default value if HasValidValue is false.

            Setting the value also makes HasValidValue true and ErrorValue null.
## Version Information

---

##### 
Obsolete (compiler warning) in 10.10Obsolete (compiler warning) in 10.9Obsolete (compiler warning) in 10.8Obsolete (compiler warning) in 10.7Obsolete (compiler warning) in 10.6Obsolete (compiler warning) in 10.5Obsolete (compiler warning) in 10.4Obsolete (compiler warning) in 10.3Obsolete (compiler warning) in 10.2Obsolete (compiler warning) in 10.1Obsolete (compiler warning) in 10.0Obsolete (compiler warning) in 7.14Obsolete (compiler warning) in 7.13Obsolete (compiler warning) in 7.12Obsolete (compiler warning) in 7.11
## See Also

---

##### Reference
[DataValueT Class](T_Spotfire_Dxp_Data_DataValue_1.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)