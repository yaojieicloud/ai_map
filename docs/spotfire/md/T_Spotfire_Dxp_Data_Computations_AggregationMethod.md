# AggregationMethod Class

| AggregationMethod Class | Spotfire 15.1 API Reference |
| --- | --- |
This class is used as the base class for aggregation methods.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Data.ComputationsDataMethod](T_Spotfire_Dxp_Data_Computations_DataMethod.md)Spotfire.Dxp.Data.ComputationsAggregationMethod[Spotfire.Dxp.Application.ExtensionCustomAggregationMethod](T_Spotfire_Dxp_Application_Extension_CustomAggregationMethod.md)Namespace:[Spotfire.Dxp.Data.Computations](N_Spotfire_Dxp_Data_Computations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public abstract class AggregationMethod : DataMethod, IPublicMethod
```

The AggregationMethod type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Abstraction](P_Spotfire_Dxp_Data_Computations_AggregationMethod_Abstraction.md) | Only applicable for aggregation methods. Returns true if the returned value from the method exists in the data; otherwise false. E.g., Sum is an abstraction but Max is not. |
|   | [Description](P_Spotfire_Dxp_Data_Computations_AggregationMethod_Description.md) | Description of what the method does. This is shown in the user interface to describe to the user how to use the method. |
|   | [DisplayName](P_Spotfire_Dxp_Data_Computations_AggregationMethod_DisplayName.md) | Display name for method name. This is not the name used in expressions but the name shown in the UI. |
|   | [MethodCategory](P_Spotfire_Dxp_Data_Computations_AggregationMethod_MethodCategory.md) | The category is AggregationMethod.(Overrides[DataMethodMethodCategory](P_Spotfire_Dxp_Data_Computations_DataMethod_MethodCategory.md).) |
|   | [MethodNamespace](P_Spotfire_Dxp_Data_Computations_DataMethod_MethodNamespace.md) | Gets the namespace of the method. All method has to have a namespace.(Inherited from[DataMethod](T_Spotfire_Dxp_Data_Computations_DataMethod.md).) |
|   | [Name](P_Spotfire_Dxp_Data_Computations_DataMethod_Name.md) | Gets the name of the method as used in expressions.(Inherited from[DataMethod](T_Spotfire_Dxp_Data_Computations_DataMethod.md).) |
|   | [RequiredLicense](P_Spotfire_Dxp_Data_Computations_DataMethod_RequiredLicense.md) | Gets the license that is needed for use of this data method. By default all methods have an AlwaysEnabled license.(Inherited from[DataMethod](T_Spotfire_Dxp_Data_Computations_DataMethod.md).) |
|   | [Section](P_Spotfire_Dxp_Data_Computations_AggregationMethod_Section.md) | Which section should the method be part of, see the Sections class for predefined sections. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CreateAccumulatorCore](M_Spotfire_Dxp_Data_Computations_AggregationMethod_CreateAccumulatorCore.md) | Create an accumulator. A unique instance of the IAccumulator class should be returned for each call. |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Remarks

---
This class cannot be inherited from, see the CustomAggregationMethod class for

            creating custom aggregation methods.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Computations Namespace](N_Spotfire_Dxp_Data_Computations.md)