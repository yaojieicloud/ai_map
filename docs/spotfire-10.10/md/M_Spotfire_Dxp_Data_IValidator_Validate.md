# IValidatorValidate Method

| IValidatorValidate Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Validates an value.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[IValidator Interface](T_Spotfire_Dxp_Data_IValidator.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)