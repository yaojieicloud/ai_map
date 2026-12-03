# DataFunctionExpressionFunctionCollectionTryGetValue Method

| DataFunctionExpressionFunctionCollectionTryGetValue Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Tries to get an expression function with the given name.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public bool TryGetValue( string name, out DataFunctionExpressionFunction value )
```

##### Parameters
nameType:SystemStringThe name.valueType:[Spotfire.Dxp.Data.DataFunctionsDataFunctionExpressionFunction](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionExpressionFunction.md)The value.
##### Return Value
Type:BooleanTrue if the expression function was found; false otherwise.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataFunctionExpressionFunctionCollection Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionExpressionFunctionCollection.md)[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)