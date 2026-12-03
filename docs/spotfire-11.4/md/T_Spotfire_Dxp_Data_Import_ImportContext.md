# ImportContext Class

| ImportContext Class | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
This is a context object that is used by a[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)during import. It is used to gain access to the services provided by the application.

            It can be accessed from theAnalysisApplicationobject.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.ImportImportContextNamespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public class ImportContext : IServiceProvider
```

The ImportContext type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [ParameterManager](P_Spotfire_Dxp_Data_Import_ImportContext_ParameterManager.md) | Gets the parameter manager. |
|   | [PromptService](P_Spotfire_Dxp_Data_Import_ImportContext_PromptService.md) | Gets the prompt service. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | [GetService(Type)](M_Spotfire_Dxp_Data_Import_ImportContext_GetService.md) | Gets the service object of the specified type. |
|   | [GetServiceT](M_Spotfire_Dxp_Data_Import_ImportContext_GetService__1.md) | Convenience method to fetch a service. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Extension Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [GetServiceTService](M_Spotfire_Dxp_Framework_Services_Extensions_GetService__1.md) | Convenience generic extension method that calls GetService(Type) and casts the result.(Defined by[Extensions](T_Spotfire_Dxp_Framework_Services_Extensions.md).) |
Top
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)