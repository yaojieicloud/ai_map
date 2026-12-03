# DataFunctionOutputCollectionTryGetValue Method

| DataFunctionOutputCollectionTryGetValue Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Tries to get a[DataFunctionOutput](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutput.md)for theoutputParameter.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public bool TryGetValue( OutputParameter outputParameter, out DataFunctionOutput dataFunctionOutput )
```

##### Parameters
outputParameterType:[Spotfire.Dxp.Data.DataFunctionsOutputParameter](T_Spotfire_Dxp_Data_DataFunctions_OutputParameter.md)The output parameter.dataFunctionOutputType:[Spotfire.Dxp.Data.DataFunctionsDataFunctionOutput](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutput.md)The output definition.
##### Return Value
Type:BooleanTrue if it was possible to get the input; false otherwise.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataFunctionOutputCollection Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputCollection.md)[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)