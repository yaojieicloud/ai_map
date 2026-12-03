# Spotfire.Dxp.Application.Extension Namespace

| Spotfire.Dxp.Application.Extension Namespace | Spotfire 15.1 API Reference |
| --- | --- |
TheSpotfire.Dxp.Application.Extensionnamespace contains classes used to extend Spotfire with new analytic capabilities.
## Classes

---

|   | Class | Description |
| --- | --- | --- |
|   | [AddIn](T_Spotfire_Dxp_Application_Extension_AddIn.md) | Base class for Spotfire AddIns. An AddIn is used to extend the application with new functionality. |
|   | [AddInApplicationEventHandlerRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_ApplicationEventHandlerRegistrar.md) | This class is used when overriding the RegisterApplicationEventHandlers(AddInApplicationEventHandlerRegistrar) method to register new application event handlers. |
|   | [AddInCalculationRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_CalculationRegistrar.md) | This class is used when overriding the RegisterCalculations method to register new calculations. |
|   | [AddInDataAdapterRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_DataAdapterRegistrar.md) | This class is used when overriding the RegisterDataAdapters(AddInDataAdapterRegistrar) method to register new data adapters. |
|   | [AddInDataFunctionExecutorRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_DataFunctionExecutorRegistrar.md) | This class is used when overriding the RegisterDataFunctionExecutors(AddInDataFunctionExecutorRegistrar) method to register new data function executors. |
|   | [AddInDataMethodRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_DataMethodRegistrar.md) | This class is used when overriding the RegisterDataMethods(AddInDataMethodRegistrar) method to register new data methods (e.g. aggregation methods). |
|   | [AddInDataSourceRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_DataSourceRegistrar.md) | This class is used when overriding the RegisterDataSources(AddInDataSourceRegistrar) method to register new data sources. |
|   | [AddInDataTransformationRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_DataTransformationRegistrar.md) | This class is used when overriding the RegisterDataTransformations(AddInDataTransformationRegistrar) method to register new data transformations. |
|   | [AddInDataWriterRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_DataWriterRegistrar.md) | This class is used when overriding the RegisterDataWriters(AddInDataWriterRegistrar) method to register new data writers. |
|   | [AddInFittingModelRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_FittingModelRegistrar.md) | This class is used when overriding the RegisterFittingModels(AddInFittingModelRegistrar) method to register new fitting models. |
|   | [AddInHelpRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_HelpRegistrar.md) | This class is used when overriding the RegisterHelp(AddInHelpRegistrar) method to register new help items. |
|   | [AddInInsightAgentRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_InsightAgentRegistrar.md) | This class is used when overriding the RegisterInsightAgents(AddInInsightAgentRegistrar) method to register new insight agents. |
|   | [AddInInsightModuleRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_InsightModuleRegistrar.md) | This class is used when overriding the RegisterInsightModules(IServiceProvider, AddInInsightModuleRegistrar) method to register new InsightModules. |
|   | [AddInPanelRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_PanelRegistrar.md) | This class is used when overriding the RegisterPanels(AddInPanelRegistrar) method to register new panels. |
|   | [AddInPersistenceManagerRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_PersistenceManagerRegistrar.md) | This class is used when overriding RegisterTypeBindings(AddInPersistenceManagerRegistrar) method to register type bindings for the deserialization engine. |
|   | [AddInPreferenceRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_PreferenceRegistrar.md) | This class is used when overriding the RegisterPreferences(AddInPreferenceRegistrar) method to register new preferences. |
|   | [AddInPropertyRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_PropertyRegistrar.md) | This class is used when overriding the RegisterProperties(AddInPropertyRegistrar) method to register new properties. |
|   | [AddInServiceProvider](T_Spotfire_Dxp_Application_Extension_AddIn_ServiceProvider.md) | This class is used when overriding one of the OnGlobalServiceRegistered, OnUserServicesRegistered or OnAnalysisServicesRegistered methods. |
|   | [AddInServiceRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_ServiceRegistrar.md) | This class is used when overriding one of the RegisterGlobalServices, RegisterUserServices or RegisterAnalysisServices methods. |
|   | [AddInToolRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_ToolRegistrar.md) | This class is used when overriding the RegisterTools(AddInToolRegistrar) method to register new tools. |
|   | [AddInValueRendererRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_ValueRendererRegistrar.md) | This class is used when overriding the RegisterValueRenderers(AddInValueRendererRegistrar) method to register new value renderers. |
|   | [AddInViewRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_ViewRegistrar.md) | This class is used when overriding the RegisterViews(AddInViewRegistrar) method to register new views (e.g. a visualization Control). |
|   | [AddInVirtualColumnRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_VirtualColumnRegistrar.md) | This class is used when overriding the RegisterVirtualColumnProducers(AddInVirtualColumnRegistrar) method to register new virtual column producers. |
|   | [AddInVisualRegistrar](T_Spotfire_Dxp_Application_Extension_AddIn_VisualRegistrar.md) | This class is used when overriding the RegisterVisuals(AddInVisualRegistrar) method to register new visuals. |
|   | [ConfiguredVisualFactoryT](T_Spotfire_Dxp_Application_Extension_ConfiguredVisualFactory_1.md) | Factory base class for creating configured visuals. A configured visual gives a new unique CustomTypeIdentifier to an existing visual. Override this class to provide new AutoConfigure logic for the visual. |
|   | [CustomAggregationMethod](T_Spotfire_Dxp_Application_Extension_CustomAggregationMethod.md) | Base class for custom aggregation methods. |
|   | [CustomApplicationEventHandler](T_Spotfire_Dxp_Application_Extension_CustomApplicationEventHandler.md) | Base class for objects that monitor and react to major events in the application, such as when a new instance of AnalysisApplication has been created. |
|   | [CustomCalculationTSettings, TResults](T_Spotfire_Dxp_Application_Extension_CustomCalculation_2.md) | Obsolete.Base class for custom calculations. Extend this class to implement a custom calculation. |
|   | [CustomCalculationFactoryTCalculation](T_Spotfire_Dxp_Application_Extension_CustomCalculationFactory_1.md) | Use to register a CustomCalculationTSettings, TResults with a AddInCalculationRegistrar in an AddIn |
|   | [CustomColumnMethodT](T_Spotfire_Dxp_Application_Extension_CustomColumnMethod_1.md) | Base class for custom data methods that operate on columns. |
|   | [CustomControlState](T_Spotfire_Dxp_Application_Extension_CustomControlState.md) | Obsolete.Abstract base class for implementing state for custom web controls. |
|   | [CustomControlStateTNode](T_Spotfire_Dxp_Application_Extension_CustomControlState_1.md) | Obsolete.Base class for implementing state for custom web controls. |
|   | [CustomDataFunctionExecutor](T_Spotfire_Dxp_Application_Extension_CustomDataFunctionExecutor.md) | Implement this class to provide a CustomDataFunctionExecutor that can be used to execute DataFunctions. |
|   | [CustomDataRowReader](T_Spotfire_Dxp_Application_Extension_CustomDataRowReader.md) | Base class for custom data readers. Extend this class to implement a custom data reader. This can be used in for example a CustomDataSource or a CustomDataTransformation |
|   | [CustomDataSource](T_Spotfire_Dxp_Application_Extension_CustomDataSource.md) | Base class for custom data sources. Extend this class to implement a custom data source. |
|   | [CustomDataTransformation](T_Spotfire_Dxp_Application_Extension_CustomDataTransformation.md) | Base class for custom data transformations. To create a custom transformation you need to extend this class and CustomDataRowReader, register the transformation class in your AddIn by using the overriddenRegisterDataTransformations(AddInDataTransformationRegistrar). If necessary create a UI and register in the overridden RegisterViews(AddInViewRegistrar) together with your transformation. |
|   | [CustomDataWriter](T_Spotfire_Dxp_Application_Extension_CustomDataWriter.md) | Base class for custom data writers. Extend this class to implement a custom data writer. |
|   | [CustomDocumentInsightAgent](T_Spotfire_Dxp_Application_Extension_CustomDocumentInsightAgent.md) | Base class for custom insight agents that analyze the analysis as a whole rather than a single visualization. |
|   | [CustomDocumentInsightAgentFactoryT](T_Spotfire_Dxp_Application_Extension_CustomDocumentInsightAgentFactory_1.md) | Custom factory class for creating custom document insight agents. |
|   | [CustomExportTool](T_Spotfire_Dxp_Application_Extension_CustomExportTool.md) | This is the base class when creating a custom export tool. |
|   | [CustomFileDataSource](T_Spotfire_Dxp_Application_Extension_CustomFileDataSource.md) | Base class for custom file data sources. Extend this class to implement a custom file data source. |
|   | [CustomFileDataSourceFactoryT](T_Spotfire_Dxp_Application_Extension_CustomFileDataSourceFactory_1.md) | Base class for factories that create a CustomFileDataSource. data source. |
|   | [CustomFittingModel](T_Spotfire_Dxp_Application_Extension_CustomFittingModel.md) | Extension point for custom fitting models. |
|   | [CustomFittingModelPropertyNames](T_Spotfire_Dxp_Application_Extension_CustomFittingModel_PropertyNames.md) | Contains property name constants for the public properties of CustomFittingModel. |
|   | [CustomFittingModelFactoryT](T_Spotfire_Dxp_Application_Extension_CustomFittingModelFactory_1.md) | Base class for factories that create a CustomFittingModel. |
|   | [CustomLicense](T_Spotfire_Dxp_Application_Extension_CustomLicense.md) | Base class for custom licenses. |
|   | [CustomLicenseFunctions](T_Spotfire_Dxp_Application_Extension_CustomLicense_Functions.md) | Contains the functions of the CustomLicense. |
|   | [CustomMarkingInsightAgent](T_Spotfire_Dxp_Application_Extension_CustomMarkingInsightAgent.md) | Base class for implementing custom MarkingInsightAgents. |
|   | [CustomMarkingInsightAgentFactoryT](T_Spotfire_Dxp_Application_Extension_CustomMarkingInsightAgentFactory_1.md) | Custom factory class for creating custom marking insight agents. |
|   | [CustomMenuGroup](T_Spotfire_Dxp_Application_Extension_CustomMenuGroup.md) | Represents a menu group that is associated with one or more CustomToolTContext. The menu group appears as a sub-menu in the user interface. |
|   | [CustomNode](T_Spotfire_Dxp_Application_Extension_CustomNode.md) | Base class for custom nodes. |
|   | [CustomNodePropertyNames](T_Spotfire_Dxp_Application_Extension_CustomNode_PropertyNames.md) | Contains property name constants for the public properties of CustomNode. |
|   | [CustomPanel](T_Spotfire_Dxp_Application_Extension_CustomPanel.md) | Base class for custom panels. |
|   | [CustomPanelFactoryT](T_Spotfire_Dxp_Application_Extension_CustomPanelFactory_1.md) | Base class for factories that create a CustomPanel. |
|   | [CustomPanelView](T_Spotfire_Dxp_Application_Extension_CustomPanelView.md) | Base class for the view of a CustomPanel. |
|   | [CustomPanelViewT](T_Spotfire_Dxp_Application_Extension_CustomPanelView_1.md) | Represents the view of a CustomPanel. |
|   | [CustomPreference](T_Spotfire_Dxp_Application_Extension_CustomPreference.md) | Extend this class to implement a set of preferences that are persisted locally and on the Spotfire Server. |
|   | [CustomRowMethodT](T_Spotfire_Dxp_Application_Extension_CustomRowMethod_1.md) | Base class for custom data methods that operate on rows. |
|   | [CustomShareToolTContext](T_Spotfire_Dxp_Application_Extension_CustomShareTool_1.md) | This is the base class when creating a custom share tool. |
|   | [CustomToolTContext](T_Spotfire_Dxp_Application_Extension_CustomTool_1.md) | This class is the base class to use when creating a custom tool. |
|   | [CustomTypeIdentifier](T_Spotfire_Dxp_Application_Extension_CustomTypeIdentifier.md) | An instance of this class identifies a custom extension type. The identifier should be valid between versions of the extension, even if the actual extension type changes. A CustomTypeIdentifier is created by declaring a class that inherits from CustomTypeIdentifiers. |
|   | [CustomTypeIdentifiers](T_Spotfire_Dxp_Application_Extension_CustomTypeIdentifiers.md) | Base class for custom type identifier definitions. |
|   | [CustomValueRenderer](T_Spotfire_Dxp_Application_Extension_CustomValueRenderer.md) | Extension point for custom value renderers. |
|   | [CustomValueRendererFactoryTRenderer, TSettings](T_Spotfire_Dxp_Application_Extension_CustomValueRendererFactory_2.md) | Base class for factories that create a CustomValueRenderer. |
|   | [CustomValueRendererSettings](T_Spotfire_Dxp_Application_Extension_CustomValueRendererSettings.md) | Extension point for custom value renderer settings. |
|   | [CustomValueRendererSettingsPropertyNames](T_Spotfire_Dxp_Application_Extension_CustomValueRendererSettings_PropertyNames.md) | Contains property name constants for the public properties of CustomValueRendererSettings. |
|   | [CustomVirtualColumnProducer](T_Spotfire_Dxp_Application_Extension_CustomVirtualColumnProducer.md) | An abstract class for implementing custom virtual column producers. |
|   | [CustomVirtualColumnProducerVirtualColumnInputIdentifiers](T_Spotfire_Dxp_Application_Extension_CustomVirtualColumnProducer_VirtualColumnInputIdentifiers.md) | Implement this to contain VirtualColumnInputIdentifier objects to uniquely identify each input collection in this VirtualColumnProducer. |
|   | [CustomVirtualValueWorkerTModel](T_Spotfire_Dxp_Application_Extension_CustomVirtualValueWorker_1.md) | Derive from this class to implement a class that produces data values from other data values. |
|   | [CustomVisual](T_Spotfire_Dxp_Application_Extension_CustomVisual.md) | Base class for custom visuals. |
|   | [CustomVisualPropertyNames](T_Spotfire_Dxp_Application_Extension_CustomVisual_PropertyNames.md) | Contains property name constants for the public properties of CustomVisual. |
|   | [CustomVisualFactoryT](T_Spotfire_Dxp_Application_Extension_CustomVisualFactory_1.md) | Factory base class for creating custom visuals. A custom visual inherits from CustomVisual. Extend this class to provide AutoConfigure logic to your visual. |
|   | [CustomVisualInsightAgent](T_Spotfire_Dxp_Application_Extension_CustomVisualInsightAgent.md) | Base class for implementing custom VisualInsightAgents. |
|   | [CustomVisualInsightAgentFactoryT](T_Spotfire_Dxp_Application_Extension_CustomVisualInsightAgentFactory_1.md) | Custom factory class for creating custom visual insight agents. |
|   | [CustomVisualization](T_Spotfire_Dxp_Application_Extension_CustomVisualization.md) | Base class for custom visualizations. |
|   | [CustomVisualizationPropertyNames](T_Spotfire_Dxp_Application_Extension_CustomVisualization_PropertyNames.md) | Contains property name constants for the public properties of CustomVisualization. |
|   | [CustomVisualView](T_Spotfire_Dxp_Application_Extension_CustomVisualView.md) | Base class for the view of a CustomVisual. |
|   | [CustomVisualViewT](T_Spotfire_Dxp_Application_Extension_CustomVisualView_1.md) | Represents the view of a CustomVisual. |
|   | [CustomWorkerTModel, TItem](T_Spotfire_Dxp_Application_Extension_CustomWorker_2.md) | Base class for custom workers. To create a custom worker, inherit from this class and implement either DoWorkCore or DoBatchWorkCore |
|   | [CustomWorkerFactoryTWorker, TModel](T_Spotfire_Dxp_Application_Extension_CustomWorkerFactory_2.md) | Base class for factories that create a CustomWorkerTModel, TItem. |
|   | [ExtensionIcon](T_Spotfire_Dxp_Application_Extension_ExtensionIcon.md) | Represents an icon shown for custom extensions in menus and toolbars. |
|   | [RenderArgs](T_Spotfire_Dxp_Application_Extension_RenderArgs.md) | Obsolete.Encapsulates the arguments to the RenderCore(RenderArgs) method. |
|   | [ValueRendererFactory](T_Spotfire_Dxp_Application_Extension_ValueRendererFactory.md) | An abstract class defining a factory for value renderers. |
|   | [ValueRendererFactoryTRenderer, TSettings](T_Spotfire_Dxp_Application_Extension_ValueRendererFactory_2.md) | An abstract class defining a factory for value renderers. |
|   | [VisualControlStateTVisual, TValue](T_Spotfire_Dxp_Application_Extension_VisualControlState_2.md) | Obsolete.Keeps the state and visual model for a custom visual web control. The state is used to preserve data related to layout and rendering of a web control, which is important for web controls since they are disposed after they have been rendered. Typically, this can be used to implement more efficient tooltips. The state is cleared when the model must be re-rendered, that is, when the TVisual's GetRenderTrigger fires. |
|   | [VisualFactory](T_Spotfire_Dxp_Application_Extension_VisualFactory.md) | Do not use this class directly, instead see the CustomVisualFactoryT. |
|   | [VisualFactoryT](T_Spotfire_Dxp_Application_Extension_VisualFactory_1.md) | Template base class for Visual Factory implementations. |

## Interfaces

---

|   | Interface | Description |
| --- | --- | --- |
|   | [ILegendOwner](T_Spotfire_Dxp_Application_Extension_ILegendOwner.md) | Interface used for legend integration in the Spotfire Web Player. If a CustomVisualization or a CustomVisual implements this interface, the Web Player will display a button in the visualization title bar to show or hide the legend. |

## Enumerations

---

|   | Enumeration | Description |
| --- | --- | --- |
|   | [RenderHint](T_Spotfire_Dxp_Application_Extension_RenderHint.md) | RenderHint indicating what the result will be used for. |
|   | [VisualCategory](T_Spotfire_Dxp_Application_Extension_VisualCategory.md) | Defines what category a visual belongs to. |
