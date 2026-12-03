# DataTypeValidate Method

| DataTypeValidate Method | Spotfire 15.1 API Reference |
| --- | --- |
Validates a value with the representation type.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool Validate( Object value, out string error )
```

##### Parameters
valueType:SystemObjectThe value to validate.errorType:SystemStringContains an error description if the result wasfalse.
##### Return Value
Type:Booleantrueif the value is valid; otherwisefalse.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown if the value is null. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataType Class](T_Spotfire_Dxp_Data_DataType.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)