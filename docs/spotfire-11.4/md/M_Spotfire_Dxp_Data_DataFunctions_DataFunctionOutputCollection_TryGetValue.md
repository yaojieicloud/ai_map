# DataFunctionOutputCollectionTryGetValue Method

| DataFunctionOutputCollectionTryGetValue Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Tries to get a[DataFunctionOutput](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutput.md)for theoutputParameter.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataFunctionOutputCollection Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputCollection.md)[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)