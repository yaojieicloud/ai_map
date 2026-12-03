# DataFunctionExecute Method

| DataFunctionExecute Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Asynchronously executes the data function.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataFunction Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunction.md)Execute Overload[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)