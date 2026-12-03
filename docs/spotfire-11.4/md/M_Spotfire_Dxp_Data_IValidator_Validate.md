# IValidatorValidate Method

| IValidatorValidate Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Validates an value.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[IValidator Interface](T_Spotfire_Dxp_Data_IValidator.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)