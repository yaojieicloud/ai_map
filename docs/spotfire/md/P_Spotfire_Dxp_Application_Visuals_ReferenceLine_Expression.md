# ReferenceLineExpression Property

| ReferenceLineExpression Property | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Gets or sets the expression used to calculate the value to draw at 

            when line type is Expression.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use FittingModels instead.")] public string Expression { get; set; }
```

##### Property Value
Type:String
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | this property is set tonull. |
| ArgumentException | this property is set to an empty expression. |
| [ExpressionException](T_Spotfire_Dxp_Data_Exceptions_ExpressionException.md) | this property is set to an expression that is not valid, for example it refers to an axis other than[Axis](T_Spotfire_Dxp_Application_Visuals_Axis.md)or the expression does not return a numeric result. |

## Version Information

---

##### 
Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5Obsolete (compiler warning) in 12.4Obsolete (compiler warning) in 12.3Obsolete (compiler warning) in 12.2Obsolete (compiler warning) in 12.1
## See Also

---

##### Reference
[ReferenceLine Class](T_Spotfire_Dxp_Application_Visuals_ReferenceLine.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)