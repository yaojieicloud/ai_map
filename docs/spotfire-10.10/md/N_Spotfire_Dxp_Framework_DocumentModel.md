# Spotfire.Dxp.Framework.DocumentModel Namespace

| Spotfire.Dxp.Framework.DocumentModel Namespace | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
TheSpotfire.Dxp.Framework.DocumentModelnamespace contains classes for managing the analysis document.
## Classes

---

|   | Class | Description |
| --- | --- | --- |
|   | [AggregatedTransactionHandle](T_Spotfire_Dxp_Framework_DocumentModel_AggregatedTransactionHandle.md) | A handle to an aggregated transaction. |
|   | [ClosingEventArgsT](T_Spotfire_Dxp_Framework_DocumentModel_ClosingEventArgs_1.md) | Event arguments used for events that signal that the document is about to be closed. |
|   | [DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md) | Abstract base class for all Document Nodes. |
|   | [DocumentNodePropertyNames](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_PropertyNames.md) | The property names for DocumentNode. Base class for PropertyNames classes in all classes deriving from DocumentNode. |
|   | [DocumentNodeDictionaryTKey, TValue](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeDictionary_2.md) | Abstract base class for dictionary-like document nodes. It contains standard IListT methods to modify the collection. |
|   | [DocumentNodeDictionaryTKey, TValuePropertyNames](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeDictionary_2_PropertyNames.md) | Contains property name constants for the public properties of DocumentNodeDictionaryTKey, TValue. |
|   | [DocumentNodeHandle](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeHandle.md) | A handle to a document node. |
|   | [DocumentNodeHandleT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeHandle_1.md) | A typed handle to a document node of type T. |
|   | [DocumentNodeKeyedCollectionBaseTKey, TNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeKeyedCollectionBase_2.md) | Obsolete.Provides the abstract base class for a collection whose keys are embedded in the values. |
|   | [DocumentNodeKeyedCollectionBaseTKey, TNodePropertyNames](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeKeyedCollectionBase_2_PropertyNames.md) | Contains property name constants for the public properties of DocumentNodeKeyedCollectionBaseTKey, TNode. |
|   | [DocumentNodeListT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeList_1.md) | Abstract base class for list-like document nodes. It contains standard IListT methods to modify the collection. |
|   | [DocumentNodeListBaseT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md) | Abstract base class for list-like document nodes. It does not expose any public methods to modify the collection, it is up to derived classes to do so. |
|   | [DocumentNodeListBaseTPropertyNames](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1_PropertyNames.md) | Contains property name constants for the public properties of DocumentNodeListBaseT. |
|   | [DocumentNodeSetT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeSet_1.md) | Base class for set-like document nodes. |
|   | [DocumentNodeSetTPropertyNames](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeSet_1_PropertyNames.md) | Contains property name constants for the public properties of DocumentNodeSetT. |
|   | [DocumentView](T_Spotfire_Dxp_Framework_DocumentModel_DocumentView.md) | This class is used to control which view of the document that is used when getting and settings properties of the document model. A document has multiple views if the user has opened multiple browser tabs for the document in the web client, or if a javascript mashup uses multiple views. Each view of the document can have different values for active page, active visualization, active data table, active marking, and active filtering selection. The value of these properties depends on the currently active view of the document. This class provides the API for getting and setting the current view of the document. We will refer to these properties as view properties. The current document view is stored in a thread static variable and is thus associated with the current thread. |
|   | [ExternalEventManager](T_Spotfire_Dxp_Framework_DocumentModel_ExternalEventManager.md) | A manager for external event handlers. |
|   | [ImmutableAttribute](T_Spotfire_Dxp_Framework_DocumentModel_ImmutableAttribute.md) | Types marked with this attribute are considered immutable by the fail-early check that requires that all values used in the document are immutable. IMPORTANT NOTE: Do not mark a type with an ImmutableAttribute if the state of an instance of the type can be manipulated after the instance has been constructed. Failure to follow this guideline may lead to undo/redo bugs and crashes. |
|   | [InternalEventManager](T_Spotfire_Dxp_Framework_DocumentModel_InternalEventManager.md) | A manager for internal event handlers. |
|   | [PropertyName](T_Spotfire_Dxp_Framework_DocumentModel_PropertyName.md) | Represents the identity of a property on a DocumentNode. |
|   | [RollbackException](T_Spotfire_Dxp_Framework_DocumentModel_RollbackException.md) | This exception is thrown if the document model framework fails to rollback the state of the document after an exception was thrown during a transaction. |
|   | [RuntimeConstantT](T_Spotfire_Dxp_Framework_DocumentModel_RuntimeConstant_1.md) | Holds a constant value that is lazily computed when first accessed. If the value implements IDisposable, it is disposed when the owning DocumentNode is detached. |
|   | [RuntimePropertyT](T_Spotfire_Dxp_Framework_DocumentModel_RuntimeProperty_1.md) | Holds a value that is lazily computed when accessed. |
|   | [Trigger](T_Spotfire_Dxp_Framework_DocumentModel_Trigger.md) | The abstract base class for triggers. |
|   | [TypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md) | An instance of this class identifies a document node type. The identifier is valid between TIBCO Spotfire versions, whereas the actual Type of the node might change. |
|   | [TypeIdentifiers](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifiers.md) | Base class for TypeIdentifier definitions. |
|   | [UndoableCrossReferencePropertyT](T_Spotfire_Dxp_Framework_DocumentModel_UndoableCrossReferenceProperty_1.md) | Manages a property that does not own its value. Assignments to the property will be recorded as undoable commands. |
|   | [UndoableDictionaryTKey, TValue](T_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2.md) | A dictionary where all operations are undoable. |
|   | [UndoableKeyedCollectionTKey, TNode](T_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2.md) | An undoable collection of document nodes that behaves like a hybrid between a list and a dictionary. |
|   | [UndoableListT](T_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1.md) | A list of T where all operations on the list are undoable. |
|   | [UndoablePropertyT](T_Spotfire_Dxp_Framework_DocumentModel_UndoableProperty_1.md) | Manages a property that owns its value and where assignments to the property will be recorded as undoable commands. |
|   | [UndoableSetT](T_Spotfire_Dxp_Framework_DocumentModel_UndoableSet_1.md) | A set of items where all operations are undoable. |

## Interfaces

---

|   | Interface | Description |
| --- | --- | --- |
|   | [INodeContext](T_Spotfire_Dxp_Framework_DocumentModel_INodeContext.md) | An interface which declares methods for accessing the context of a node. |
|   | [ITransactions](T_Spotfire_Dxp_Framework_DocumentModel_ITransactions.md) | Declares methods for executing transactions on the document. |

## Delegates

---

|   | Delegate | Description |
| --- | --- | --- |
|   | [ClosingEventArgsTCloseAction](T_Spotfire_Dxp_Framework_DocumentModel_ClosingEventArgs_1_CloseAction.md) | The delegate type used for close actions. |
|   | [DependencyDeclarer](T_Spotfire_Dxp_Framework_DocumentModel_DependencyDeclarer.md) | Obsolete.A delegate that declares the dependencies of a RuntimePropertyT. |
|   | [Executor](T_Spotfire_Dxp_Framework_DocumentModel_Executor.md) | The type of delegates passed to the ITransactions methods. |
|   | [ExternalEventHandler](T_Spotfire_Dxp_Framework_DocumentModel_ExternalEventHandler.md) | The type of external event handlers. |
|   | [InternalEventHandler](T_Spotfire_Dxp_Framework_DocumentModel_InternalEventHandler.md) | The type of an internal event handler. |
|   | [PropertyComputerT](T_Spotfire_Dxp_Framework_DocumentModel_PropertyComputer_1.md) | A delegate that computes the values of a RuntimePropertyT. |
|   | [ReferenceTriggerDeclarerT](T_Spotfire_Dxp_Framework_DocumentModel_ReferenceTriggerDeclarer_1.md) | Delegate that shall compute a Trigger. Used by MutablePropertyTrigger. |
|   | [StatelessDependencyDeclarer](T_Spotfire_Dxp_Framework_DocumentModel_StatelessDependencyDeclarer.md) | A delegate that declares the dependencies of an EventRelay and RuntimePropertyT given the document node that owns the runtime property or event relay. |
|   | [StatelessPropertyComputerT](T_Spotfire_Dxp_Framework_DocumentModel_StatelessPropertyComputer_1.md) | A delegate that computes the value of a RuntimePropertyT given the document node that owns the runtime property. |

## Enumerations

---

|   | Enumeration | Description |
| --- | --- | --- |
|   | [EventRelayMode](T_Spotfire_Dxp_Framework_DocumentModel_EventRelayMode.md) | Controls how the event relay propagates events in the different views of the document. A document has multiple views if the user has opened multiple browser tabs for the document in the web client, or if a javascript mashup uses multiple views. Each view of the document can have different values for active page, active visualization, active data table, active marking, and active filtering selection. The value of these properties depends on the currently active view of the document. This type is used to control how events from these properties are propagated. See DocumentView for further documentation. |
|   | [InternalEventExecutionMode](T_Spotfire_Dxp_Framework_DocumentModel_InternalEventExecutionMode.md) | Controls how an internal event handler should be executed in the different views of the document. A document has multiple views if the user has opened multiple browser tabs for the document in the web client, or if a javascript mashup uses multiple views. Each view of the document can have different values for active page, active visualization, active data table, active marking, and active filtering selection. The value of these properties depends on the currently active view of the document. We will refer to these properties as view properties. |
