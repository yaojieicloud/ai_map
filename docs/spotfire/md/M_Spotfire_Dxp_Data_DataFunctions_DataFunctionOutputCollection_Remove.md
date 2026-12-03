# DataFunctionOutputCollectionRemove Method

| DataFunctionOutputCollectionRemove Method | Spotfire 15.1 API Reference |
| --- | --- |
Removes the[DataFunctionOutput](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutput.md)for theoutputParameter.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool Remove( OutputParameter outputParameter )
```

##### Parameters
outputParameterType:[Spotfire.Dxp.Data.DataFunctionsOutputParameter](T_Spotfire_Dxp_Data_DataFunctions_OutputParameter.md)The output parameter to remove the output for.
##### Return Value
Type:BooleanTrue if theoutputParameterwas present and could be removed, false otherwise.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown if theoutputParameteris null. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataFunctionOutputCollection Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputCollection.md)[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)