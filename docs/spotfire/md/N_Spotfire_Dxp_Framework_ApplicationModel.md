# Spotfire.Dxp.Framework.ApplicationModel Namespace

| Spotfire.Dxp.Framework.ApplicationModel Namespace | Spotfire 15.1 API Reference |
| --- | --- |
TheSpotfire.Dxp.Framework.ApplicationModelnamespace contains classes for handling progress, adding tools to the application and registering dialogs.
## Classes

---

|   | Class | Description |
| --- | --- | --- |
|   | [ApplicationThread](T_Spotfire_Dxp_Framework_ApplicationModel_ApplicationThread.md) | This class enables pieces of code to be synchronously executed on the main application thread. This is required if the document is to be accessed from any other thread. |
|   | [CanceledException](T_Spotfire_Dxp_Framework_ApplicationModel_CanceledException.md) | Base class for exceptions used for signalling cancellation. |
|   | [ConnectivityService](T_Spotfire_Dxp_Framework_ApplicationModel_ConnectivityService.md) | Provides information about the Spotfire Server, such as its URL, whether or not it is currently available, etc. |
|   | [CredentialsModel](T_Spotfire_Dxp_Framework_ApplicationModel_CredentialsModel.md) | The base class for the generic CredentialsModel class. |
|   | [CredentialsModelT](T_Spotfire_Dxp_Framework_ApplicationModel_CredentialsModel_1.md) | A class that serves as model for credentials. |
|   | [CredentialsService](T_Spotfire_Dxp_Framework_ApplicationModel_CredentialsService.md) | The CredentialsService class is available as a user-level service. It can be used to store credentials for the current user. Set credentials are available until the user session ends - typically when the application or web browser is closed. |
|   | [DocumentOperation](T_Spotfire_Dxp_Framework_ApplicationModel_DocumentOperation.md) | Represents an operation on a document. |
|   | [DocumentOperationPropertyNames](T_Spotfire_Dxp_Framework_ApplicationModel_DocumentOperation_PropertyNames.md) | Contains property name constants for the public properties of DocumentOperation. |
|   | [DocumentSavingEventArgs](T_Spotfire_Dxp_Framework_ApplicationModel_DocumentSavingEventArgs.md) | Event arguments used for events that signal that the document is about to be saved. |
|   | [ModulesService](T_Spotfire_Dxp_Framework_ApplicationModel_ModulesService.md) | Provides access to public resources defined by the currently loaded modules. |
|   | [NotificationAction](T_Spotfire_Dxp_Framework_ApplicationModel_NotificationAction.md) | Represents an action that can be made on a notification created with the NotificationService. |
|   | [NotificationService](T_Spotfire_Dxp_Framework_ApplicationModel_NotificationService.md) | This service contains a list of notifications that contains information that the user might want to know. |
|   | [ParameterManager](T_Spotfire_Dxp_Framework_ApplicationModel_ParameterManager.md) | The ParameterManager manages the parameters associated with a document. |
|   | [Progress](T_Spotfire_Dxp_Framework_ApplicationModel_Progress.md) | Represents progress of an operation that has been started through a call to the ExecuteWithProgress(String, String, ProgressOperation). |
|   | [ProgressCanceledException](T_Spotfire_Dxp_Framework_ApplicationModel_ProgressCanceledException.md) | The exception that is thrown to indicate that a user has canceled an operation executed with progress information. |
|   | [ProgressHandle](T_Spotfire_Dxp_Framework_ApplicationModel_ProgressHandle.md) | Represents a handle to a progress, ProgressService. |
|   | [ProgressService](T_Spotfire_Dxp_Framework_ApplicationModel_ProgressService.md) | Allows operations to be executed with progress information. |
|   | [PromptCanceledException](T_Spotfire_Dxp_Framework_ApplicationModel_PromptCanceledException.md) | The exception that is thrown to indicate that a user has canceled a prompt. |
|   | [PromptService](T_Spotfire_Dxp_Framework_ApplicationModel_PromptService.md) | Allows the user to be prompted for input to various operations. |
|   | [Subprocess](T_Spotfire_Dxp_Framework_ApplicationModel_Subprocess.md) | Represents a process started from the client or web-player server. |
|   | [SubprocessService](T_Spotfire_Dxp_Framework_ApplicationModel_SubprocessService.md) | Represents a service that gives the filename of a Subprocess or Subprocess32 executable that start with the same assembly binding as calling process. |
|   | [UserContext](T_Spotfire_Dxp_Framework_ApplicationModel_UserContext.md) | Holds the information about the currently authenticated user. |
|   | [ViewRegistry](T_Spotfire_Dxp_Framework_ApplicationModel_ViewRegistry.md) | The ViewRegistry maps model types to view types for a given category of view type. |

## Delegates

---

|   | Delegate | Description |
| --- | --- | --- |
|   | [ApplicationInvocation](T_Spotfire_Dxp_Framework_ApplicationModel_ApplicationInvocation.md) | A delegate representing a parameterless method, which is used to wrap code that is to be executed through a call to Invoke(ApplicationInvocation). |
|   | [ProgressOperation](T_Spotfire_Dxp_Framework_ApplicationModel_ProgressOperation.md) | Callback for start of new progress operations. The code to run in the new progress goes in this callback. |
|   | [WorkerThreadExecutor](T_Spotfire_Dxp_Framework_ApplicationModel_WorkerThreadExecutor.md) | A delegate representing a parameterless method, which is used to wrap code that is to be executed through a call to ApplicationThread.ExecuteOnWorkerThread. |

## Enumerations

---

|   | Enumeration | Description |
| --- | --- | --- |
|   | [PromptMode](T_Spotfire_Dxp_Framework_ApplicationModel_PromptMode.md) | Specifies identifiers that represent the mode of prompting. |
|   | [PromptResult](T_Spotfire_Dxp_Framework_ApplicationModel_PromptResult.md) | Specifies identifiers that indicate the result of a prompt operation. |
|   | [UserContextRole](T_Spotfire_Dxp_Framework_ApplicationModel_UserContext_Role.md) | The administrative roles for the user. These are connected to the special user groups in the Spotfire Server. For more information about the specific roles, see section "Roles and special groups" or "System groups" in Spotfire Server manual. |
