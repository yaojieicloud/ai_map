# DataFunctionInvocationBuilderAddInputT Method (String, DataValueT)

| DataFunctionInvocationBuilderAddInputT Method (String, DataValueT) | Spotfire 15.1 API Reference |
| --- | --- |
Add a scalar input to the function invocation.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void AddInput<T>( string name, DataValue<T> value )
```

##### Parameters
nameType:SystemStringThe name of the input.valueType:[Spotfire.Dxp.DataDataValue](T_Spotfire_Dxp_Data_DataValue_1.md)TThe value of the input.
##### Type Parameters
TThe type of the value.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Ifvalue.HasValidValue isfalse. |

## Version Information

---

##### 
Supported in: 15.1, 15.0
## See Also

---

##### Reference
[DataFunctionInvocationBuilder Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionInvocationBuilder.md)AddInput Overload[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)