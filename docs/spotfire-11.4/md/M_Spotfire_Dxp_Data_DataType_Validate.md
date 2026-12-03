# DataTypeValidate Method

| DataTypeValidate Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Validates a value with the representation type.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataType Class](T_Spotfire_Dxp_Data_DataType.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)