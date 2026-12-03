# DataFunctionInvocationTryGetInput Method

| DataFunctionInvocationTryGetInput Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Try to get an input value.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public bool TryGetInput( string name, out DataRowReader value )
```

##### Parameters
nameType:SystemStringThe name of the input parameter.valueType:[Spotfire.Dxp.DataDataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md)The row reader containing the values.
##### Return Value
Type:BooleanTrue if it was possible to retrieve the input parameter value.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataFunctionInvocation Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionInvocation.md)[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)