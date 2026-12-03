# DataFlowBuilder Class

| DataFlowBuilder Class | Spotfire 15.1 API Reference |
| --- | --- |
This class is a builder that can be used to dynamically create a[DataFlow](T_Spotfire_Dxp_Data_DataFlow.md)instance.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataDataFlowBuilderNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class DataFlowBuilder : IDisposable
```

The DataFlowBuilder type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [DataFlowBuilder](M_Spotfire_Dxp_Data_DataFlowBuilder__ctor.md) | Initializes a new instance of the DataFlowBuilder class. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddTransformation](M_Spotfire_Dxp_Data_DataFlowBuilder_AddTransformation.md) | Adds a DataTransformation to the flow. |
|   | [Build](M_Spotfire_Dxp_Data_DataFlowBuilder_Build.md) | Builds a data flow that can be used as a data source. Includes the original data source and the list of all added data transformations. |
|   | [Dispose](M_Spotfire_Dxp_Data_DataFlowBuilder_Dispose.md) | Dispose method. |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | [Execute(DataSourcePromptMode)](M_Spotfire_Dxp_Data_DataFlowBuilder_Execute.md) | Executes the flow. A connection to the data source will be made using the DataSourcePromptMode. The data will be passed through the list of DataTransformation's and the result returned. |
|   | [Execute(Int32, DataSourcePromptMode)](M_Spotfire_Dxp_Data_DataFlowBuilder_Execute_1.md) | Executes the flow. A connection to the data source will be made using the DataSourcePromptMode. The data will be passed through the list of DataTransformation's up to the specified step and the result will be returned. |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [RemoveTransformation](M_Spotfire_Dxp_Data_DataFlowBuilder_RemoveTransformation.md) | Removes the last added DataTransformation. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Remarks

---
The flow is initially created from aDataSourceand then transformations
            may be added after it has been created.
After a DataSource and DataTransformation objects have been added it can also be used execute the flow up to a certain DataTransformation.

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)