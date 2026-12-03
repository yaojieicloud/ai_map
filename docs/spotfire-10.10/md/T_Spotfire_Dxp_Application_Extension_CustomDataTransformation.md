# CustomDataTransformation Class

| CustomDataTransformation Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Base class for custom data transformations. To create a custom transformation you need to extend this

             class and[CustomDataRowReader](T_Spotfire_Dxp_Application_Extension_CustomDataRowReader.md), register the transformation class in your[AddIn](T_Spotfire_Dxp_Application_Extension_AddIn.md)by 

             using the overridden[RegisterDataTransformations(AddInDataTransformationRegistrar)](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterDataTransformations.md). If necessary create a UI and register 

             in the overridden[RegisterViews(AddInViewRegistrar)](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterViews.md)together with your transformation.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.DataDataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)Spotfire.Dxp.Application.ExtensionCustomDataTransformationNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(1, 0)] public abstract class CustomDataTransformation : DataTransformation
```

The CustomDataTransformation type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [CustomDataTransformation](M_Spotfire_Dxp_Application_Extension_CustomDataTransformation__ctor.md) | Initializes a new instance of the CustomDataTransformation class. |
|   | [CustomDataTransformation(SerializationInfo, StreamingContext)](M_Spotfire_Dxp_Application_Extension_CustomDataTransformation__ctor_1.md) | Implements ISerializable. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [LoadReport](P_Spotfire_Dxp_Data_DataTransformation_LoadReport.md) | Gets the PartialDataLoadReport that can be used to report errors during connection.(Inherited from[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md).) |
|   | [Name](P_Spotfire_Dxp_Data_DataTransformation_Name.md) | Gets the display name of the transformation.(Inherited from[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md).) |
|   | [TypeId](P_Spotfire_Dxp_Data_DataTransformation_TypeId.md) | Gets the type identifier for the data source.(Inherited from[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Connect](M_Spotfire_Dxp_Data_DataTransformation_Connect.md) | Connects to the input reader. A DataRowReader can then be retrieved from the DataTransformationConnection.(Inherited from[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md).) |
|   | [ConnectCore](M_Spotfire_Dxp_Data_DataTransformation_ConnectCore.md) | Connects to the input reader. A DataRowReader can then be retrieved from the DataTransformationConnection.(Inherited from[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md).) |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | [GenerateDataHistoryCore](M_Spotfire_Dxp_Data_DataTransformation_GenerateDataHistoryCore.md) | Creates detail information for the DataTransformation. See DataHistoryBuilder for more information on how to add detailed information to the data history.(Inherited from[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md).) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | [GetObjectData](M_Spotfire_Dxp_Data_DataTransformation_GetObjectData.md) | Implements ISerializable.(Inherited from[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [ISerializableGetObjectData](M_Spotfire_Dxp_Data_DataTransformation_System_Runtime_Serialization_ISerializable_GetObjectData.md) | Implements ISerializable.(Inherited from[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md).) |
Top
## Examples

---
C#
```csharp
For the reader implementation see the example in CustomDataRowReader [Serializable] public class EveryNColumnsTransformation : CustomDataTransformation { private int n; public EveryNColumnsTransformation() { n = 2; } public int N { get { return n; } set { n = value; } } protected override DataTransformationConnection ConnectCore(ImportContext importContext, DataRowReader input) { PromptService promptService = importContext.PromptService; List<object> promptModels = new List<object>(); if (promptService.IsPromptingAllowed) { promptModels.Add(this); } //prompt for a value of N that the dialog sets directly on the promptmodel return DataTransformationConnection.CreateConnection( delegate { return new EveryNColumnsTransformationReader(input, N); }, promptModels); } public EveryNColumnsTransformation(SerializationInfo info, StreamingContext context) : base(info, context) { n = info.GetInt32("n"); } protected override void GetObjectData(SerializationInfo info, StreamingContext context) { base.GetObjectData(info, context); info.AddValue("n", n); } }
```

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)