# InformationLinkParameter Class

| InformationLinkParameter Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Defines a runtime parameter in an information link execution.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.ImportInformationLinkParameterNamespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(6, 0)] public sealed class InformationLinkParameter : ISerializable
```

The InformationLinkParameter type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [DataType](P_Spotfire_Dxp_Data_Import_InformationLinkParameter_DataType.md) | Obsolete.Gets the parameter data type. |
|   | [ElementId](P_Spotfire_Dxp_Data_Import_InformationLinkParameter_ElementId.md) | Obsolete.Gets the identifier for the element (column or procedure) in the information link that this parameter applies to. |
|   | [ElementIdentifier](P_Spotfire_Dxp_Data_Import_InformationLinkParameter_ElementIdentifier.md) | Gets the identifier for the element (column or procedure) in the information link that this parameter applies to. |
|   | [Expression](P_Spotfire_Dxp_Data_Import_InformationLinkParameter_Expression.md) | Gets the expression for a filter parameter. |
|   | [ExternalDataType](P_Spotfire_Dxp_Data_Import_InformationLinkParameter_ExternalDataType.md) | Gets the parameter data type. |
|   | [ParameterId](P_Spotfire_Dxp_Data_Import_InformationLinkParameter_ParameterId.md) | Gets a parameter identifier local for the current element (see ElementIdentifier). |
|   | [Values](P_Spotfire_Dxp_Data_Import_InformationLinkParameter_Values.md) | Gets the parameter values. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CreateFilterParameter(Guid, String, Object)](M_Spotfire_Dxp_Data_Import_InformationLinkParameter_CreateFilterParameter.md) | Creates a new InformationLinkParameter representing a filter parameter. |
|   | [CreateFilterParameter(String, String, Object)](M_Spotfire_Dxp_Data_Import_InformationLinkParameter_CreateFilterParameter_2.md) | Obsolete.Creates a new InformationLinkParameter representing a filter parameter. |
|   | [CreateFilterParameter(Guid, String, Object, ExternalDataType)](M_Spotfire_Dxp_Data_Import_InformationLinkParameter_CreateFilterParameter_1.md) | Creates a new InformationLinkParameter representing a filter parameter. |
|   | [CreateFilterParameter(String, String, Object, String)](M_Spotfire_Dxp_Data_Import_InformationLinkParameter_CreateFilterParameter_3.md) | Obsolete.Creates a new InformationLinkParameter representing a filter parameter. |
|   | [CreateNamedParameter](M_Spotfire_Dxp_Data_Import_InformationLinkParameter_CreateNamedParameter.md) | Creates a new InformationLinkParameter that represents a named parameter defined in the information model. |
|   | [CreateReferencedParameter(Guid, String, Object)](M_Spotfire_Dxp_Data_Import_InformationLinkParameter_CreateReferencedParameter.md) | Creates a new InformationLinkParameter that represents a local parameter defined in the specified procedure element. |
|   | [CreateReferencedParameter(String, String, Object)](M_Spotfire_Dxp_Data_Import_InformationLinkParameter_CreateReferencedParameter_1.md) | Obsolete.Creates a new InformationLinkParameter that represents a local parameter defined in the specified procedure element. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [ISerializableGetObjectData](M_Spotfire_Dxp_Data_Import_InformationLinkParameter_System_Runtime_Serialization_ISerializable_GetObjectData.md) | Populates a SerializationInfo with the data needed to serialize the target object. |
Top
## Remarks

---
There are three kinds of parameters that may be defined by this class; named parameters, filter parameters and referenced (procedure) parameters.
A named parameter points to a predefined named parameter in an information link. The parameter name is identified by the ParameterId property. Named parameters may also be passed in a configuration block when opening an analysis. Including a named parameter in the InformationLinkDataSource constructor will override any parameter with the same name passed in a configuration block. For information on how to set up named parameters in an information link see the 'Parameterized Information Link' topic in TIBCO Spotfire - User's Manual.

A filter parameter adds a filter to a column in an information link. The column is identified by the ElementId property. The filter is defined by the Expression property, which is essentially a SQL expression with placeholders for the column identifier and parameter values: %Column% - Placeholder for a source column identifier. The placeholder may occur one or several times in the expression, for example "%Column% in ... or %Column% = ...". %Values% - Placeholder for the parameter values as a list, for example "%Column% in (%Values%)". %Value[n]%, where n=0,1,.. - Placeholder for one of the parameter values, for example "%Column% between %Values[0]% and %Values[1]%". %Value% - Short for %Value[0]%. Placeholder for a single parameter value, for example "%Column% <= %Value%".

A referenced parameter represents a procedure parameter. The procedure is identified by the ElementId property and the parameter name is identified by the ParameterId property.
The following data types are supported:
- String - Representation type: System.String
- Integer - Representation type: System.Int32
- Real - Representation type: System.Double
- Date - Representation type: System.DateTime
- Time - Representation type: System.DateTime
- DateTime - Representation type: System.DateTime
- Clob - Representation type: System.String
- Blob - Representation type: System.byte[]

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)