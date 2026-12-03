# FittingModel Class

| FittingModel Class | Spotfire 15.1 API Reference |
| --- | --- |
Abstract base class for fitting models. See the[CustomFittingModel](T_Spotfire_Dxp_Application_Extension_CustomFittingModel.md)class for

            creating custom fitting models.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)Spotfire.Dxp.Application.Visuals.FittingModelsFittingModelMore...Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(71, 0)] public abstract class FittingModel : DocumentNode
```

The FittingModel type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [FittingModel](M_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel__ctor.md) | Implements ISerializable. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [CalculateOnUntransformedValues](P_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_CalculateOnUntransformedValues.md) | Gets or sets a value indicating whether scale transforms should be applied before fitting or after evaluating the curve. If true the fitted curves will not be affected by the scale transforms. This can be useful for certain fitting models where the fitting algorithm assumes untransformed data, or when the user wants to fit on the original data values regardless of the applied transforms. |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Enabled](P_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_Enabled.md) | Gets or sets a value indicating whether this FittingModel is enabled. |
|   | [IndividualFittingModes](P_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_IndividualFittingModes.md) | The visualization features to calculate curves for. Features may be combined, which will result in one curve per combination. |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [LimitToMarking](P_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_LimitToMarking.md) | Gets or sets a value indicating whether the fitting model should only include marked data when fitting. When true the active marking from the owning visual will limit the data used to perform the curve fit. Note that for some fitting model that don't use the visualization data, this property has no effect. |
|   | [ManualUpdate](P_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_ManualUpdate.md) | Gets or sets a value indicating whether to use manual updates. |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [TypeId](P_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_TypeId.md) | Gets the type identifier for this fitting model. The type identifiers for the built-in fitting models are defined in FittingModelTypeIdentifiers. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [ConfigureModelCore](M_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_ConfigureModelCore.md) | Override this method to configure the fitting model. |
|   | [CreateCurve](M_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_CreateCurve.md) | Creates a new curve. |
|   | [CreateEventRelay(PropertyName, StatelessDependencyDeclarer)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_CreateEventRelay.md) | Creates an event relay. An event relay is a property in the document model which propagates event. An event is raised for the event relay whenever when the trigger returned by the specified dependencyDeclarer fires.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [CreateEventRelay(PropertyName, StatelessDependencyDeclarer, EventRelayMode)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_CreateEventRelay_1.md) | Creates an event relay. An event relay is a property in the document model which propagates event. An event is raised for the event relay whenever when the trigger returned by the specified dependencyDeclarer fires.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [CreatePoint](M_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_CreatePoint.md) | Creates a new point. |
|   | [CreatePropertyT(PropertyName, UndoableListT)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_CreateProperty__1_1.md) | Creates an UndoableListT and assigns it to the specified field. The UndoableListT will have the specified propertyName.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [CreatePropertyT(PropertyName, UndoableSetT)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_CreateProperty__1_3.md) | Creates an UndoableSetT and assigns it to the specified field. The UndoableSetT will have the specified propertyName.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [CreatePropertyTNode(PropertyName, UndoableCrossReferencePropertyTNode, TNode)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_CreateProperty__1.md) | Creates an UndoableCrossReferencePropertyT and assigns it to the specified field. The UndoableCrossReferencePropertyT will have the specified propertyName and initialValue.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [CreatePropertyT(PropertyName, UndoablePropertyT, T)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_CreateProperty__1_2.md) | Creates an UndoablePropertyT and assigns it to the specified field. The UndoablePropertyT will have the specified propertyName and initialValue.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [CreatePropertyTKey, TValue(PropertyName, UndoableDictionaryTKey, TValue)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_CreateProperty__2_1.md) | Creates an UndoableDictionaryTKey, TValue and assigns it to the specified field. The UndoableDictionaryTKey, TValue will have the specified propertyName.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [CreatePropertyTKey, TNode(PropertyName, PropertyName, UndoableKeyedCollectionTKey, TNode)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_CreateProperty__2.md) | Creates an UndoableKeyedCollectionTKey, TNode and assigns it to the specified field. The UndoableKeyedCollectionTKey, TNode will have the specified propertyName.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [CreateReadOnlyPropertyT](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_CreateReadOnlyProperty__1.md) | Creates a read-only property of type T and assigns it to the specified field.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [CreateRuntimeConstantT](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_CreateRuntimeConstant__1.md) | Creates a runtime constant. A runtime constant is a property in the document model whose value is computed once when first accessed. The value is then disposed along with the DocumentNode.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [CreateRuntimePropertyT](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_CreateRuntimeProperty__1.md) | Creates a RuntimePropertyT.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DeclareInternalEventHandlers](M_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_DeclareInternalEventHandlers.md) | Override this method to declare handlers of internal events.(Overrides[DocumentNodeDeclareInternalEventHandlers(InternalEventManager)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_DeclareInternalEventHandlers.md).) |
|   | [DeserializePropertyT(SerializationInfo, StreamingContext, PropertyName, UndoableCrossReferencePropertyT)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_DeserializeProperty__1.md) | Deserializes an UndoableCrossReferencePropertyT with value of type T stored in info with key propertyName.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DeserializePropertyT(SerializationInfo, StreamingContext, PropertyName, UndoableListT)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_DeserializeProperty__1_1.md) | Deserializes an UndoableListT with value of type T stored in info with key given by propertyName.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DeserializePropertyT(SerializationInfo, StreamingContext, PropertyName, UndoablePropertyT)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_DeserializeProperty__1_2.md) | Deserializes an UndoablePropertyT with value of type T stored in info with key propertyName.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DeserializePropertyT(SerializationInfo, StreamingContext, PropertyName, UndoableSetT)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_DeserializeProperty__1_3.md) | Deserializes an UndoableSetT with value of type T stored in info with key propertyName.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DeserializePropertyTKey, TValue(SerializationInfo, StreamingContext, PropertyName, UndoableDictionaryTKey, TValue)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_DeserializeProperty__2_1.md) | Deserializes an UndoableDictionaryTKey, TValue stored in info with key given by propertyName.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DeserializePropertyTKey, TNode(SerializationInfo, StreamingContext, PropertyName, PropertyName, UndoableKeyedCollectionTKey, TNode)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_DeserializeProperty__2.md) | Deserializes an UndoableKeyedCollectionTKey, TNode stored in info with key given by propertyName.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DeserializeReadOnlyPropertyT](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_DeserializeReadOnlyProperty__1.md) | Deserializes a read-only property of type T stored in info with key propertyName.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DuplicateSubtreeT](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_DuplicateSubtree__1.md) | Returns a copy of the sub tree spanned from this node that has the same outwards non-owning references. The returned copy will be in state New and is intended to be attached to the document immediately.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | [Fit](M_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_Fit.md) | Performs the fitting operation. |
|   | [ForEachNodeInSubTreeTNode](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_ForEachNodeInSubTree__1.md) | Applies the specified action to all nodes of the specified type in the subtree spanned from this node, including this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [GetConfigureModelTriggerCore](M_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_GetConfigureModelTriggerCore.md) | Override this method to provide a Trigger that fires when the fitting model needs to be reconfigured. |
|   | [GetCurve](M_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_GetCurve.md) | Gets the curve with the specified name. |
|   | [GetObjectData](M_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_GetObjectData.md) | Implements ISerializable.(Overrides[DocumentNodeGetObjectData(SerializationInfo, StreamingContext)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_GetObjectData.md).) |
|   | [GetPersistedTypeName](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_GetPersistedTypeName.md) | Can be used in the deserialization constructor to get the type name that the class corresponding to this class had when it was originally serialized. Will return null if the specified caller type has no correspondence in the serialized information(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [GetPersistedVersion](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_GetPersistedVersion.md) | Can be used in the deserialization constructor to get the persistence version that this class was marked with when it was originally serialized. Will return null if the specified caller type has no correspondence in the serialized information(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [GetPoint](M_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_GetPoint.md) | Gets the point with the specified name. |
|   | [GetResultsDataSource](M_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_GetResultsDataSource.md) | Gets the current results as a data source. |
|   | [GetResultTriggerCore](M_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_GetResultTriggerCore.md) | Method called by the framework to get a Trigger that fires when the results become invalid. Subclasses should override this method if they declare properties that affect the result. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [InternalTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_InternalTransaction.md) | Starts an internal transaction on the document model by executing the specified executor delegate.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [OnConfigure](M_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_OnConfigure.md) | Allows a node to configure itself to the surrounding document.(Overrides[DocumentNodeOnConfigure](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_OnConfigure.md).) |
|   | [OnConfigured](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_OnConfigured.md) | Allows a node to configure itself to the surrounding document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [OnReconfigure](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_OnReconfigure.md) | Allows a node to reconfigure itself to a new part of the surrounding document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [OnReconfigured](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_OnReconfigured.md) | Allows a node to reconfigure itself to a new part of the surrounding document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [SerializePropertyT(SerializationInfo, StreamingContext, UndoableCrossReferencePropertyT)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_SerializeProperty__1.md) | Serializes an Undoable*Property with value of type T storing it in info with key property.Name.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [SerializePropertyT(SerializationInfo, StreamingContext, UndoableListT)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_SerializeProperty__1_1.md) | Serializes an UndoableList with values of type T storing it in info with key list.Name.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [SerializePropertyT(SerializationInfo, StreamingContext, UndoablePropertyT)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_SerializeProperty__1_2.md) | Serializes an UndoableProperty with value of type T storing it in info with key property.Name.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [SerializePropertyT(SerializationInfo, StreamingContext, UndoableSetT)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_SerializeProperty__1_3.md) | Serializes an UndoableSet storing it in info with key given by the property name of the set.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [SerializePropertyTKey, TValue(SerializationInfo, StreamingContext, UndoableDictionaryTKey, TValue)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_SerializeProperty__2.md) | Serializes an UndoableDictionary storing it in info with key given by the property name of the dictionary.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [SerializePropertyTKey, TNode(SerializationInfo, StreamingContext, UndoableKeyedCollectionTKey, TNode)](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_SerializeProperty__2_1.md) | Serializes an UndoableKeyedCollectionTKey, TNode storing it in info with key given by the property name of the keyedCollection.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [SerializeReadOnlyPropertyT](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_SerializeReadOnlyProperty__1.md) | Serializes a read-only property of type T stored in info with key propertyName.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [SupportsVisualConfigurationCore](M_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_SupportsVisualConfigurationCore.md) | Tells whether a class implementing FittingModel supports the specified VisualContent instance. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [Update](M_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_Update.md) | Forces an update of this fitting model. Only allowed if ManualUpdate is set to true. |
|   | [ValidateAttached](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_ValidateAttached.md) | Validates that the node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [INodeContextGetAncestorT](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_INodeContext_GetAncestor__1.md) | Implements GetAncestorT.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [INodeContextGetServiceT](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_INodeContext_GetService__1.md) | Implements GetServiceT.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [INodeContextIsDescendantOf](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_INodeContext_IsDescendantOf.md) | Implements IsDescendantOf(DocumentNode).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsBeginAggregatedTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_BeginAggregatedTransaction.md) | Implements BeginAggregatedTransaction.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteInvisibleTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteInvisibleTransaction.md) | Implements ExecuteInvisibleTransaction(Executor).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteInvisibleTransaction2](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteInvisibleTransaction2.md) | Implements ExecuteInvisibleTransaction(Executor) for the Action Mods API.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteStickyTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteStickyTransaction.md) | Implements ExecuteStickyTransaction(Guid, Executor).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteStickyTransaction2](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteStickyTransaction2.md) | Implements ExecuteStickyTransaction(Guid, Executor) for the Action Mods API.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteTransaction.md) | Implements ExecuteTransaction(Executor).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteTransaction2](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteTransaction2.md) | Implements ExecuteTransaction(Executor) for the Action Mods API.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)Spotfire.Dxp.Application.Visuals.FittingModelsFittingModel[Spotfire.Dxp.Application.ExtensionCustomFittingModel](T_Spotfire_Dxp_Application_Extension_CustomFittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModelsArpsDeclineCurveFittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_ArpsDeclineCurveFittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModelsColumnValuesLine](T_Spotfire_Dxp_Application_Visuals_FittingModels_ColumnValuesLine.md)[Spotfire.Dxp.Application.Visuals.FittingModelsExponentialFittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_ExponentialFittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModelsForecastHoltWintersFittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_ForecastHoltWintersFittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModelsGaussianFittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_GaussianFittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModelsLogarithmicFittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_LogarithmicFittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModelsLogisticRegressionFittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_LogisticRegressionFittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModelsPolynomialFittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_PolynomialFittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModelsPowerFittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_PowerFittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModelsQ1Q3LineFittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_Q1Q3LineFittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModelsReferenceCurveFittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceCurveFittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModelsReferenceLineFittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceLineFittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModelsStraightLineFittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_StraightLineFittingModel.md)