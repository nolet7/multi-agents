{{- define "sre-copilot.name" -}}
sre-copilot
{{- end -}}

{{- define "sre-copilot.fullname" -}}
{{- printf "%s" .Release.Name | trunc 63 | trimSuffix "-" -}}
{{- end -}}

{{- define "sre-copilot.labels" -}}
app.kubernetes.io/name: {{ include "sre-copilot.name" . }}
app.kubernetes.io/instance: {{ .Release.Name }}
app.kubernetes.io/version: {{ .Chart.AppVersion | quote }}
app.kubernetes.io/managed-by: {{ .Release.Service }}
{{- end -}}

{{- define "sre-copilot.serviceAccountName" -}}
{{- if .Values.serviceAccount.create -}}
{{ default (include "sre-copilot.fullname" .) .Values.serviceAccount.name }}
{{- else -}}
{{ default "default" .Values.serviceAccount.name }}
{{- end -}}
{{- end -}}
