# DataFunctionOutputCollectionSetDataColumnPropertyOutput Method

| DataFunctionOutputCollectionSetDataColumnPropertyOutput Method | Spotfire 15.1 API Reference |
| --- | --- |
Sets the output to a update a[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)[DataProperty](T_Spotfire_Dxp_Data_DataProperty.md)for theoutputParameter.

            If the property is not present it will be created.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public PropertyOutput SetDataColumnPropertyOutput( OutputParameter outputParameter, string propertyName, DataColumn dataColumn )
```

##### Parameters
outputParameterType:[Spotfire.Dxp.Data.DataFunctionsOutputParameter](T_Spotfire_Dxp_Data_DataFunctions_OutputParameter.md)The output parameter.propertyNameType:SystemStringThe property name.dataColumnType:[Spotfire.Dxp.DataDataColumn](T_Spotfire_Dxp_Data_DataColumn.md)The data column.
##### Return Value
Type:[PropertyOutput](T_Spotfire_Dxp_Data_DataFunctions_PropertyOutput.md)The newly created[PropertyOutput](T_Spotfire_Dxp_Data_DataFunctions_PropertyOutput.md).
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown if any of the inputs are null. |
| ArgumentException | Thrown ifpropertyNameis the empty string. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataFunctionOutputCollection Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputCollection.md)[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)