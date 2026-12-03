# ConditionValueCreateLiteral Method (Object, DataType)

| ConditionValueCreateLiteral Method (Object, DataType) | Spotfire 15.1 API Reference |
| --- | --- |
Creates a[ConditionValue](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ConditionValue.md)containing the specified literal.Namespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static ConditionValue CreateLiteral( Object literal, DataType dataType )
```

##### Parameters
literalType:SystemObjectThe literal.dataTypeType:[Spotfire.Dxp.DataDataType](T_Spotfire_Dxp_Data_DataType.md)The data type for the literal.
##### Return Value
Type:[ConditionValue](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ConditionValue.md)The newly created[ConditionValue](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ConditionValue.md).
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if the literal is of other data type than the given. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ConditionValue Structure](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ConditionValue.md)CreateLiteral Overload[Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)