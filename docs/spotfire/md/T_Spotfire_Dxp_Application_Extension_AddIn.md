# AddIn Class

| AddIn Class | Spotfire 15.1 API Reference |
| --- | --- |
Base class for Spotfire AddIns.

            An AddIn is used to extend the application with new functionality.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.ExtensionAddInNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public abstract class AddIn
```

The AddIn type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddIn](M_Spotfire_Dxp_Application_Extension_AddIn__ctor.md) | Initializes a new instance of type AddIn. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [OnAnalysisServicesRegistered](M_Spotfire_Dxp_Application_Extension_AddIn_OnAnalysisServicesRegistered.md) | Override this method to lookup and access analysis services during the per-analysis startup phase of the application. |
|   | [OnGlobalServicesRegistered](M_Spotfire_Dxp_Application_Extension_AddIn_OnGlobalServicesRegistered.md) | Override this method to lookup and access global services during the global startup phase of the application. |
|   | [OnUserServicesRegistered](M_Spotfire_Dxp_Application_Extension_AddIn_OnUserServicesRegistered.md) | Override this method to lookup and access user services during the per-user startup phase of the application. |
|   | [RegisterAnalysisServices](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterAnalysisServices.md) | Override this method to register one or more analysis services with the application. |
|   | [RegisterApplicationEventHandlers](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterApplicationEventHandlers.md) | Override this method to register one or more application event handlers. These are objects of classes deriving from CustomApplicationEventHandler. |
|   | [RegisterCalculations](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterCalculations.md) | Obsolete.Override this method to extend the application with new calculations. For each new calculation, it is registered with the AddInCalculationRegistrar. |
|   | [RegisterDataAdapters](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterDataAdapters.md) | Override this method to extend the application with new data adapters. For each new type of data adapter, a DataAdapterFactory is registered with the AddInDataAdapterRegistrar. |
|   | [RegisterDataFunctionExecutors](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterDataFunctionExecutors.md) | Override this method to register data function executors with the application. |
|   | [RegisterDataMethods](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterDataMethods.md) | Override this method to extend the application with new data methods (e.g. aggregation methods). For each new data method, it is registered with the AddInDataMethodRegistrar. |
|   | [RegisterDataSources](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterDataSources.md) | Override this method to extend the application with new data sources. For each new type of data source, a DataSourceFactory is registered with the AddInDataSourceRegistrar. |
|   | [RegisterDataTransformations](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterDataTransformations.md) | Override this method to extend the application with new data transformations. For each new type of data transformation, a DataTransformationFactory is registered with the AddInDataTransformationRegistrar. |
|   | [RegisterDataWriters](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterDataWriters.md) | Override this method to extend the application with new data writers. For each new type of data writer, a DataWriterFactory is registered with the AddInDataWriterRegistrar. |
|   | [RegisterFittingModels](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterFittingModels.md) | Override this method to register custom fitting models with the application. For each new type of fitting model, a FittingModelFactory is registered with the AddInFittingModelRegistrar. |
|   | [RegisterGlobalServices](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterGlobalServices.md) | Override this method to register one or more global services with the application. |
|   | [RegisterHelp](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterHelp.md) | Override this method to register help items with the application. |
|   | [RegisterInsightAgents](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterInsightAgents.md) | Override this method to register insight agents with the application. Use the registrar to register MarkingInsightAgent and VisualInsightAgent implementations. |
|   | [RegisterInsightModules](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterInsightModules.md) | Override this method to register InsightModules with the application. For each new type of InsightModule, it is registered with the AddInInsightModuleRegistrar. |
|   | [RegisterPanels](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterPanels.md) | Override this method to extend the application with new panels. For each new type of panel, a CustomPanelFactoryT is registered with the AddInPanelRegistrar. |
|   | [RegisterPreferences](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterPreferences.md) | Override this method to register custom preferences with the application. For each new type of preference, a CustomPreference is registered with the AddInPreferenceRegistrar. |
|   | [RegisterProperties](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterProperties.md) | Override this method to register custom properties with the application. Each property will be added to the DataPropertyRegistry. |
|   | [RegisterTools](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterTools.md) | Override this method to extend the application with new tools. Each new tool should inherit from CustomToolTContext, and is then registered with the AddInToolRegistrar. |
|   | [RegisterTypeBindings](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterTypeBindings.md) | Override this method to register type bindings used to resolve backward compatibility deserialization issues for .dxp files. |
|   | [RegisterUserServices](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterUserServices.md) | Override this method to register one or more user services with the application. |
|   | [RegisterValueRenderers](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterValueRenderers.md) | Override this method to register value renderer producers with the application. For each new type of value renderer producer, a ValueRendererFactory is registered with the AddInValueRendererRegistrar. |
|   | [RegisterViews](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterViews.md) | Override this method to register views for model objects such as tools. Each new view is registered with the AddInViewRegistrar. |
|   | [RegisterVirtualColumnProducers](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterVirtualColumnProducers.md) | Override this method to register virtual column producers with the application. For each new type of virtual column producer, a VirtualColumnProducerFactory is registered with the AddInVirtualColumnRegistrar. |
|   | [RegisterVisuals](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterVisuals.md) | Override this method to extend the application with new visuals (e.g. plots). For each new type of visual, a VisualFactory is registered with the AddInVisualRegistrar. |
Top
## Remarks

---
Inherit from this class and override one or more of the Register methods

            to register extensions, for example a[CustomToolTContext](T_Spotfire_Dxp_Application_Extension_CustomTool_1.md)or[CustomDataSource](T_Spotfire_Dxp_Application_Extension_CustomDataSource.md).
An AddIn may not throw exceptions during its initialization. If it does, Spotfire will crash at startup.

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)