# Spotfire.Dxp.Data.Computations Namespace

| Spotfire.Dxp.Data.Computations Namespace | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
TheSpotfire.Dxp.Data.Computationsnamespace contains classes and registries for extending DXP with new calculation methods.
## Classes

---

|   | Class | Description |
| --- | --- | --- |
|   | [AggregationMethod](T_Spotfire_Dxp_Data_Computations_AggregationMethod.md) | This class is used as the base class for aggregation methods. |
|   | [ArgumentTypeList](T_Spotfire_Dxp_Data_Computations_ArgumentTypeList.md) | Defines a list of argument types. This is used to define the type of a calculation method. The elements in the collection are the DataTypes of the column arguments to the calculation method. |
|   | [ColumnMethodT](T_Spotfire_Dxp_Data_Computations_ColumnMethod_1.md) | Base class for calculation methods which operates on columns. |
|   | [DataMethod](T_Spotfire_Dxp_Data_Computations_DataMethod.md) | This class is the base class for all calculation methods. |
|   | [DataMethodCategory](T_Spotfire_Dxp_Data_Computations_DataMethodCategory.md) | This enumeration class is used to specify the category of a DataMethod. |
|   | [RowMethodT](T_Spotfire_Dxp_Data_Computations_RowMethod_1.md) | Base class for calculation methods which operates on rows. |
|   | [Sections](T_Spotfire_Dxp_Data_Computations_Sections.md) | The DataMethods are grouped into sections (ex. Text, Math, etc.) when presented in the user interface. This class contains the predefined sections which methods can be part of. |

## Interfaces

---

|   | Interface | Description |
| --- | --- | --- |
|   | [IAccumulator](T_Spotfire_Dxp_Data_Computations_IAccumulator.md) | This is the interface that a CustomAggregationMethod implement to perform the actual calculation. The accumulator is created in a factory method on the CustomAggregationMethod class. Before the calculation starts the Initialize method is called and when the calculation is complete then the Terminate method is called terminate the calculation allowing the Result property to be used to retrieve the result. |
|   | [IDependentAccumulator](T_Spotfire_Dxp_Data_Computations_IDependentAccumulator.md) | Extension of the IAccumulator interface. This is the interface for accumulators that depend on the values from other accumulators to calculate the result. |
|   | [IIterativeAccumulator](T_Spotfire_Dxp_Data_Computations_IIterativeAccumulator.md) | Extension of the IAccumulator interface for methods which are iterative. |
|   | [IPublicMethod](T_Spotfire_Dxp_Data_Computations_IPublicMethod.md) | Interface for method which should be shown in the UI. |
|   | [ISortedAccumulator](T_Spotfire_Dxp_Data_Computations_ISortedAccumulator.md) | Extension of the IAccumulator interface. This is the interface for accumulators that depend on the sorted rows. |
