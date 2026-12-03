# DataFlowBuilderExecute Method (Int32, DataSourcePromptMode)

| DataFlowBuilderExecute Method (Int32, DataSourcePromptMode) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Executes the flow. A connection to theDataSourcewill

            be made using the[DataSourcePromptMode](T_Spotfire_Dxp_Data_DataSourcePromptMode.md). The data will be passed through the

            list of[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)'s up to the specified step and the result will be returned.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public DataRowReader Execute( int transformationIndex, DataSourcePromptMode promptMode )
```

##### Parameters
transformationIndexType:SystemInt32At which transformation the execution should stop,0to just execute theDataSource.promptModeType:[Spotfire.Dxp.DataDataSourcePromptMode](T_Spotfire_Dxp_Data_DataSourcePromptMode.md)The prompt mode.
##### Return Value
Type:[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md)The resulting[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md).
## Remarks

---
The user of this method should not dispose the returned[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md).
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataFlowBuilder Class](T_Spotfire_Dxp_Data_DataFlowBuilder.md)Execute Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)