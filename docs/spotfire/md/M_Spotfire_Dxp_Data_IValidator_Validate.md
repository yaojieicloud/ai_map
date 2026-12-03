# IValidatorValidate Method

| IValidatorValidate Method | Spotfire 15.1 API Reference |
| --- | --- |
Validates an value.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
bool Validate( Object item, out string error )
```

##### Parameters
itemType:SystemObjectThe item to validate.errorType:SystemStringContains an error message describing why the value was not valid if the

            validation did not succeed.
##### Return Value
Type:BooleanTrue if the item was valid; false otherwise.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[IValidator Interface](T_Spotfire_Dxp_Data_IValidator.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)