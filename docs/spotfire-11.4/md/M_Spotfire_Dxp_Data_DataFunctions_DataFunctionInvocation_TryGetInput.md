# DataFunctionInvocationTryGetInput Method

| DataFunctionInvocationTryGetInput Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Try to get an input value.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataFunctionInvocation Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionInvocation.md)[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)