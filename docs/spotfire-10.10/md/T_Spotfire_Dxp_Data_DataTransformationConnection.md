# DataTransformationConnection Class

| DataTransformationConnection Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents a connected[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md). The connection

            is created when the transformation is bound to a[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md)that is used as input to the transformation.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataDataTransformationConnectionNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract class DataTransformationConnection : IDisposable
```

The DataTransformationConnection type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [DataTransformationConnection](M_Spotfire_Dxp_Data_DataTransformationConnection__ctor.md) | Initializes a new instance of the DataTransformationConnection class. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Close](M_Spotfire_Dxp_Data_DataTransformationConnection_Close.md) | Synonym for Dispose. |
|   | [CreateConnection(DataTransformationConnectionTransformationExecutor)](M_Spotfire_Dxp_Data_DataTransformationConnection_CreateConnection.md) | Create a default DataTransformationConnection instance. |
|   | [CreateConnection(DataTransformationConnectionTransformationExecutor, IEnumerableObject)](M_Spotfire_Dxp_Data_DataTransformationConnection_CreateConnection_1.md) | Create a default DataTransformationConnection instance. |
|   | [Dispose](M_Spotfire_Dxp_Data_DataTransformationConnection_Dispose.md) | Disposes of the connection. |
|   | [Dispose(Boolean)](M_Spotfire_Dxp_Data_DataTransformationConnection_Dispose_1.md) | Disposes of the connection. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | [ExecuteTransformation](M_Spotfire_Dxp_Data_DataTransformationConnection_ExecuteTransformation.md) | Performs prompting for all the prompt models and after that is finished the transformation is executed and the resulting DataRowReader is returned. |
|   | [ExecuteTransformationCore](M_Spotfire_Dxp_Data_DataTransformationConnection_ExecuteTransformationCore.md) | The implementor should execute the transformation with the current settings and returns the resulting DataRowReader. |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | [GetPromptModelsCore](M_Spotfire_Dxp_Data_DataTransformationConnection_GetPromptModelsCore.md) | This method is used to provide the prompt models that should be used for the data source. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Remarks

---
A connection is used to support perform prompting in a[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)before returning the[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md).
A creator of a transformation typically does not need to explicitly implement this class but can instead use the factory methods CreateConnection(DataTransformationConnectionTransformationExecutor) or CreateConnection(DataTransformationConnectionTransformationExecutor, IEnumerableObject).

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)