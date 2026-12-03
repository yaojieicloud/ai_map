# DataFunctionOutputCollectionSetDataColumnPropertyOutput Method

| DataFunctionOutputCollectionSetDataColumnPropertyOutput Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Sets the output to a update a[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)[DataProperty](T_Spotfire_Dxp_Data_DataProperty.md)for theoutputParameter.

            If the property is not present it will be created.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataFunctionOutputCollection Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputCollection.md)[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)