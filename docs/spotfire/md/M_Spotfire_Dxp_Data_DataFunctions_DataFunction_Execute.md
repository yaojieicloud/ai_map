# DataFunctionExecute Method

| DataFunctionExecute Method | Spotfire 15.1 API Reference |
| --- | --- |
Asynchronously executes the data function.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void Execute()
```

## Remarks

---
There is no guarantee regarding timing

            when the function will be executed and when it has finished executing.
If you need to know when the execute has finished then use the overload with a callback instead.

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataFunction Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunction.md)Execute Overload[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)