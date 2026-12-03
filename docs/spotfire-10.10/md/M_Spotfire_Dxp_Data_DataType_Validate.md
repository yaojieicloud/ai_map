# DataTypeValidate Method

| DataTypeValidate Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Validates a value with the representation type.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataType Class](T_Spotfire_Dxp_Data_DataType.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)