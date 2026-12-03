# DataFlowBuilderExecute Method (Int32, DataSourcePromptMode)

| DataFlowBuilderExecute Method (Int32, DataSourcePromptMode) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Executes the flow. A connection to theDataSourcewill

            be made using the[DataSourcePromptMode](T_Spotfire_Dxp_Data_DataSourcePromptMode.md). The data will be passed through the

            list of[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)'s up to the specified step and the result will be returned.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataFlowBuilder Class](T_Spotfire_Dxp_Data_DataFlowBuilder.md)Execute Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)