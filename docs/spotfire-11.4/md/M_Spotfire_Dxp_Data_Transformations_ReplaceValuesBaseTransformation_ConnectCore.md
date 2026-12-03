# ReplaceValuesBaseTransformationConnectCore Method

| ReplaceValuesBaseTransformationConnectCore Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Connects to theinputreader. A[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md)can then be retrieved from the[DataTransformationConnection](T_Spotfire_Dxp_Data_DataTransformationConnection.md).Namespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected override DataTransformationConnection ConnectCore( ImportContext importContext, DataRowReader input )
```

##### Parameters
importContextType:[Spotfire.Dxp.Data.ImportImportContext](T_Spotfire_Dxp_Data_Import_ImportContext.md)The import context.inputType:[Spotfire.Dxp.DataDataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md)The input reader.
##### Return Value
Type:[DataTransformationConnection](T_Spotfire_Dxp_Data_DataTransformationConnection.md)The connected transformation.
## Remarks

---
Implementors of this method typically do not need to explicitly implement the[DataTransformationConnection](T_Spotfire_Dxp_Data_DataTransformationConnection.md)class but can instead use either the[CreateConnection(DataTransformationConnectionTransformationExecutor)](M_Spotfire_Dxp_Data_DataTransformationConnection_CreateConnection.md)or the[CreateConnection(DataTransformationConnectionTransformationExecutor, IEnumerableObject)](M_Spotfire_Dxp_Data_DataTransformationConnection_CreateConnection_1.md)method.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ReplaceValuesBaseTransformation Class](T_Spotfire_Dxp_Data_Transformations_ReplaceValuesBaseTransformation.md)[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)