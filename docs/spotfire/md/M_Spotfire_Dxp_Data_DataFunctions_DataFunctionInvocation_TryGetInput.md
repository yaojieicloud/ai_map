# DataFunctionInvocationTryGetInput Method

| DataFunctionInvocationTryGetInput Method | Spotfire 15.1 API Reference |
| --- | --- |
Try to get an input value.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataFunctionInvocation Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionInvocation.md)[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)