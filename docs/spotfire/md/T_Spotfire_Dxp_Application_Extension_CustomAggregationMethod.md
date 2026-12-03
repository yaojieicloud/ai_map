# CustomAggregationMethod Class

| CustomAggregationMethod Class | Spotfire 15.1 API Reference |
| --- | --- |
Base class for custom aggregation methods.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Data.ComputationsDataMethod](T_Spotfire_Dxp_Data_Computations_DataMethod.md)[Spotfire.Dxp.Data.ComputationsAggregationMethod](T_Spotfire_Dxp_Data_Computations_AggregationMethod.md)Spotfire.Dxp.Application.ExtensionCustomAggregationMethodNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public abstract class CustomAggregationMethod : AggregationMethod
```

The CustomAggregationMethod type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [CustomAggregationMethod(String, String, DataType, String, String, String)](M_Spotfire_Dxp_Application_Extension_CustomAggregationMethod__ctor.md) | Create a new aggregation method. |
|   | [CustomAggregationMethod(String, String, DataType, String, String, String, LicensedFunction)](M_Spotfire_Dxp_Application_Extension_CustomAggregationMethod__ctor_1.md) | Create a new aggregation method. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [MethodCategory](P_Spotfire_Dxp_Data_Computations_AggregationMethod_MethodCategory.md) | The category is AggregationMethod.(Inherited from[AggregationMethod](T_Spotfire_Dxp_Data_Computations_AggregationMethod.md).) |
|   | [MethodNamespace](P_Spotfire_Dxp_Data_Computations_DataMethod_MethodNamespace.md) | Gets the namespace of the method. All method has to have a namespace.(Inherited from[DataMethod](T_Spotfire_Dxp_Data_Computations_DataMethod.md).) |
|   | [Name](P_Spotfire_Dxp_Data_Computations_DataMethod_Name.md) | Gets the name of the method as used in expressions.(Inherited from[DataMethod](T_Spotfire_Dxp_Data_Computations_DataMethod.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CreateAccumulatorCore](M_Spotfire_Dxp_Data_Computations_AggregationMethod_CreateAccumulatorCore.md) | Create an accumulator. A unique instance of the IAccumulator class should be returned for each call.(Inherited from[AggregationMethod](T_Spotfire_Dxp_Data_Computations_AggregationMethod.md).) |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [SpecifyArgumentTypesCore](M_Spotfire_Dxp_Application_Extension_CustomAggregationMethod_SpecifyArgumentTypesCore.md) | Override this method to specify the argument types. |
|   | [SpecifyColumnPropertiesUsedCore](M_Spotfire_Dxp_Application_Extension_CustomAggregationMethod_SpecifyColumnPropertiesUsedCore.md) | Override this method to specify which column properties the custom method uses. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)