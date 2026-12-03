# ConditionValueCreateLiteral Method (Object, DataType)

| ConditionValueCreateLiteral Method (Object, DataType) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates a[ConditionValue](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ConditionValue.md)containing the specified literal.Namespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ConditionValue Structure](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ConditionValue.md)CreateLiteral Overload[Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)