# DataFlowBuilderExecute Method (Int32, DataSourcePromptMode)

| DataFlowBuilderExecute Method (Int32, DataSourcePromptMode) | Spotfire 15.1 API Reference |
| --- | --- |
Executes the flow. A connection to the data source will

            be made using the[DataSourcePromptMode](T_Spotfire_Dxp_Data_DataSourcePromptMode.md). The data will be passed through the

            list of[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)'s up to the specified step and the result will be returned.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public DataRowReader Execute( int transformationIndex, DataSourcePromptMode promptMode )
```

##### Parameters
transformationIndexType:SystemInt32At which transformation the execution should stop,0to just execute the data source.promptModeType:[Spotfire.Dxp.DataDataSourcePromptMode](T_Spotfire_Dxp_Data_DataSourcePromptMode.md)The prompt mode.
##### Return Value
Type:[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md)The resulting[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md).
## Remarks

---
The user of this method should not dispose the returned[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md).
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataFlowBuilder Class](T_Spotfire_Dxp_Data_DataFlowBuilder.md)Execute Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)